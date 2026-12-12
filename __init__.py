"""
@author: Musk
@title: ImageCrypt
@nickname: ImageCrypt
@description: This extension provides nodes for encrypting and decrypting images within ComfyUI.
"""

# Reference: https://github.com/comfyanonymous/ComfyUI_examples/blob/master/custom_nodes/example_node.py

NODE_CLASS_MAPPINGS = {}
NODE_DISPLAY_NAME_MAPPINGS = {}

try:
    from .image_crypt import ImageEncrypt, ImageDecryptFromFile, ImageDecryptFromPath, ImageDecryptBatch

    NODE_CLASS_MAPPINGS.update({
        "ImageEncrypt": ImageEncrypt,
        "ImageDecryptFromFile": ImageDecryptFromFile,
        "ImageDecryptFromPath": ImageDecryptFromPath,
        "ImageDecryptBatch": ImageDecryptBatch,
    })

    NODE_DISPLAY_NAME_MAPPINGS.update({
        "ImageEncrypt": "Image Encrypt",
        "ImageDecryptFromFile": "Image Decrypt (File)",
        "ImageDecryptFromPath": "Image Decrypt (Path/URL)",
        "ImageDecryptBatch": "Image Decrypt (Batch)",
    })

    print("### ImageCrypt: Loaded")
except ImportError:
    print("### ImageCrypt: Import failed, please reinstall dependencies.")


__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

