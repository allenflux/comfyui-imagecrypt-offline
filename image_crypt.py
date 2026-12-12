
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_d3ea327b96'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '.', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import os
import torch
import numpy as np
from PIL import Image
from hashlib import sha256
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import folder_paths

# HEIC 输出已停用：PIL 没有 HEIC 保存格式（pillow_heif 注册名为 HEIF），原版选 HEIC 必报 KeyError；
# 改成 HEIF 保存后，生产镜像（pillow_heif 1.5.0，192 核）编码 HEIC 会线程失控，故整体停用
# import pillow_heif

from .media_metadata import probe_metadata

MIME_TYPES = {"PNG": "image/png", "JPEG": "image/jpeg", "WEBP": "image/webp", "GIF": "image/gif"}

class ImageEncrypt:
    OUTPUT_NODE = True

    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "image": ("IMAGE", ),
                "encrypt": ("BOOLEAN", {"default": True}),
                "key": ("STRING", {"multiline": False, "default": ""}),
                "format": (["PNG", "JPEG", "WEBP", "GIF"],),  # "HEIC" 已停用，原因见文件头注释
                "algorithm": (["AES-GCM", "AES-CBC"],),
            },
            "optional": {
                "filename_prefix": ("STRING", {"default": "ImageCrypt"}),
                "subfolder": ("STRING", {"default": ""}),
            }
        }

    RETURN_TYPES = ()
    RETURN_NAMES = ()
    FUNCTION = "encrypt_image"
    CATEGORY = "ImageCrypt"

    def encrypt_image(self, image: torch.Tensor, encrypt: bool, key: str, format: str, algorithm: str, filename_prefix: str = "ImageCrypt", subfolder: str = ""):
        import io

        base_output_dir = folder_paths.get_output_directory()
        output_dir = os.path.join(base_output_dir, subfolder)
        os.makedirs(output_dir, exist_ok=True)

        # --- Bypass mode: save as normal image ---
        if not encrypt:
            ext_map = {"PNG": ".png", "JPEG": ".jpg", "WEBP": ".webp", "GIF": ".gif"}  # "HEIC": ".heic" 已停用
            ext = ext_map.get(format, ".png")

            counter = 1
            while True:
                file_path_check = os.path.join(output_dir, f"{filename_prefix}_{counter:05}{ext}")
                if not os.path.exists(file_path_check):
                    break
                counter += 1

            ui_output_list = []
            for i, single_image_tensor in enumerate(image):
                img_np = single_image_tensor.cpu().numpy()
                img_pil = Image.fromarray(np.clip(img_np * 255., 0, 255).astype(np.uint8))

                file = f"{filename_prefix}_{counter+i:05}{ext}"
                file_path = os.path.join(output_dir, file)
                img_pil.save(file_path, format=format)

                ui_output_list.append({
                    "filename": file,
                    "subfolder": subfolder,
                    "type": "output"
                })

            return { "ui": { "images": ui_output_list } }

        # --- Encrypt mode ---
        if not key:
            raise ValueError("A key must be provided for encryption.")

        counter = 1
        while True:
            file_path_check = os.path.join(output_dir, f"{filename_prefix}_{counter:05}.bin")
            if not os.path.exists(file_path_check):
                break
            counter += 1

        saved_file_paths = []
        metadata_list = []
        for i, single_image_tensor in enumerate(image):
            img_np = single_image_tensor.cpu().numpy()
            img_pil = Image.fromarray(np.clip(img_np * 255., 0, 255).astype(np.uint8))
            
            buffer = io.BytesIO()
            img_pil.save(buffer, format=format)
            image_bytes = buffer.getvalue()

            format_header = format.ljust(16).encode('utf-8')
            data_to_encrypt = format_header + image_bytes

            derived_key = sha256(key.encode()).digest()
            algo_header = algorithm.ljust(16).encode('utf-8')

            file = f"{filename_prefix}_{counter+i:05}.bin"
            encrypted_file_path = os.path.join(output_dir, file)

            with open(encrypted_file_path, 'wb') as f:
                f.write(algo_header)
                
                if algorithm == "AES-CBC":
                    cipher = AES.new(derived_key, AES.MODE_CBC)
                    encrypted_bytes = cipher.encrypt(pad(data_to_encrypt, AES.block_size))
                    f.write(cipher.iv)
                    f.write(encrypted_bytes)
                
                elif algorithm == "AES-GCM":
                    cipher = AES.new(derived_key, AES.MODE_GCM)
                    encrypted_bytes, tag = cipher.encrypt_and_digest(data_to_encrypt)
                    f.write(cipher.nonce)
                    f.write(tag)
                    f.write(encrypted_bytes)
            
            ui_subfolder = os.path.join("output", subfolder) if subfolder else "output"
            saved_file_paths.append(f"Saved to: {os.path.join(ui_subfolder, file)}")

            # 加密前提取媒体元数据（仅白名单字段），随 history 输出给下游；取不到为 None，不影响加密
            metadata_list.append(probe_metadata(image_bytes, MIME_TYPES.get(format)))

        ui_output_list = []
        for path_str in saved_file_paths:
            full_path_relative_to_output = path_str.replace("Saved to: ", "")
            parts = full_path_relative_to_output.split(os.sep)
            filename = parts[-1]
            
            if len(parts) > 2:
                subfolder_name = os.path.join(*parts[1:-1])
            else:
                subfolder_name = ""

            ui_output_list.append({
                "filename": filename,
                "subfolder": subfolder_name,
                "type": "output"
            })

        for ui_item, metadata in zip(ui_output_list, metadata_list):
            if metadata:
                ui_item["metadata"] = metadata

        return { "ui": { "images": ui_output_list } }

import requests

class ImageDecryptShared:
    def _decrypt_content(self, encrypted_content, key):
        derived_key = sha256(key.encode()).digest()
        
        algo_header_bytes = encrypted_content[:16]
        encrypted_content = encrypted_content[16:]
        algorithm = algo_header_bytes.strip().decode('utf-8')
        
        decrypted_bytes = b''
        if algorithm == "AES-CBC":
            iv = encrypted_content[:16]
            encrypted_data = encrypted_content[16:]
            cipher = AES.new(derived_key, AES.MODE_CBC, iv=iv)
            decrypted_bytes = unpad(cipher.decrypt(encrypted_data), AES.block_size)
        
        elif algorithm == "AES-GCM":
            nonce = encrypted_content[:16]
            tag = encrypted_content[16:32]
            encrypted_data = encrypted_content[32:]
            cipher = AES.new(derived_key, AES.MODE_GCM, nonce=nonce)
            decrypted_bytes = cipher.decrypt_and_verify(encrypted_data, tag)
        
        else:
            raise ValueError(f"Unknown or unsupported encryption algorithm: {algorithm}")

        format_header = decrypted_bytes[:16].strip().decode('utf-8')
        image_bytes = decrypted_bytes[16:]

        import io
        buffer = io.BytesIO(image_bytes)
        img = Image.open(buffer)

        img_np = np.array(img).astype(np.float32) / 255.0
        tensor = torch.from_numpy(img_np)[None,]

        return tensor

class ImageDecryptFromFile(ImageDecryptShared):
    @classmethod
    def INPUT_TYPES(s):
        input_dir = folder_paths.get_input_directory()
        output_dir = folder_paths.get_output_directory()
        
        files = []
        for dir_path, dir_name in [(input_dir, 'input'), (output_dir, 'output')]:
            if not os.path.exists(dir_path):
                continue
            for root, _, filenames in os.walk(dir_path):
                for filename in filenames:
                    if filename.endswith('.bin'):
                        # Get path relative to the base directory (input or output)
                        relative_path = os.path.relpath(os.path.join(root, filename), dir_path)
                        # Prepend the base name (input or output)
                        files.append(os.path.join(dir_name, relative_path))

        return {
            "required": {
                "encrypted_file": (sorted(files), ),
                "key": ("STRING", {"multiline": False, "default": ""}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "decrypt_image"
    CATEGORY = "ImageCrypt"

    def decrypt_image(self, key: str, encrypted_file: str):
        if not key:
            raise ValueError("A key must be provided for decryption.")

        base_dir = os.path.dirname(folder_paths.get_input_directory())
        path_to_decrypt = os.path.join(base_dir, encrypted_file)

        if not os.path.exists(path_to_decrypt):
            raise FileNotFoundError(f"Encrypted file not found: {path_to_decrypt}")
        
        with open(path_to_decrypt, 'rb') as f:
            encrypted_content = f.read()
        
        return (self._decrypt_content(encrypted_content, key),)

class ImageDecryptFromPath(ImageDecryptShared):
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "url_or_path": ("STRING", {"multiline": False, "default": ""}),
                "key": ("STRING", {"multiline": False, "default": ""}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "decrypt_image"
    CATEGORY = "ImageCrypt"

    def decrypt_image(self, key: str, url_or_path: str):
        if not key:
            raise ValueError("A key must be provided for decryption.")

        path_to_decrypt = url_or_path.strip()
        if not path_to_decrypt:
            raise ValueError("URL/Path cannot be empty.")

        encrypted_content = b''
        if path_to_decrypt.startswith("http://") or path_to_decrypt.startswith("https://"):
            try:
                response = requests.get(path_to_decrypt)
                response.raise_for_status()
                encrypted_content = response.content
            except Exception as e:
                raise RuntimeError(f"Failed to fetch from URL: {e}")
        else:
            if not os.path.exists(path_to_decrypt):
                raise FileNotFoundError(f"Encrypted file not found: {path_to_decrypt}")
            with open(path_to_decrypt, 'rb') as f:
                encrypted_content = f.read()
        
        return (self._decrypt_content(encrypted_content, key),)

class ImageDecryptBatch(ImageDecryptShared):
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "directory": ("STRING", {"multiline": False, "default": ""}),
                "key": ("STRING", {"multiline": False, "default": ""}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "decrypt_batch"
    CATEGORY = "ImageCrypt"

    def decrypt_batch(self, key: str, directory: str):
        if not key:
            raise ValueError("A key must be provided for decryption.")
        
        if not os.path.isdir(directory):
            raise FileNotFoundError(f"Directory not found: {directory}")

        tensor_list = []
        for f_name in sorted(os.listdir(directory)):
            if f_name.endswith('.bin'):
                f_path = os.path.join(directory, f_name)
                with open(f_path, 'rb') as f:
                    encrypted_content = f.read()
                
                try:
                    decrypted_tensor = self._decrypt_content(encrypted_content, key)
                    tensor_list.append(decrypted_tensor)
                except Exception as e:
                    print(f"### ImageCrypt: Failed to decrypt {f_name}, skipping. Error: {e}")

        if not tensor_list:
            # Return an empty tensor if no files were decrypted
            return (_om.guarded_empty(0),)

        return (_om.guarded_cat(tensor_list, dim=0),)
