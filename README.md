# ImageCrypt

简体中文 · [English](README.en.md)

## 简介

加密保存生成的图片，并从文件或路径读取加密素材进行解密。

**主要功能**

- 支持 AES-GCM 与 AES-CBC 加密
- 支持 PNG、JPEG、WebP 和 GIF 格式
- 按文件、路径或整个目录解密

<a name="catalog"></a>

[查看全部 4 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>批量解密图像素材</summary>

相关节点　[Image Decrypt (Batch)](docs-cn/ports-01.md#node-1)

![批量解密图像素材](docs-cn/art/workflow.svg)

![Image Decrypt (Batch) 接线图](docs-cn/art/node-001.svg)

</details>

## ComfyUI 工作流

在画布上添加 [Image Decrypt (Batch)](docs-cn/ports-01.md#node-1)。

加密保存成图后，可以按文件或路径重新读取。需要处理整批素材时，选择对应目录并提供密钥，再将解密后的图像接入后续分支。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-imagecrypt-offline@1.0.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Image Decrypt (Batch)`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-imagecrypt-offline

Offline-ready, memory-guarded ComfyUI custom node pack (`comfyui-imagecrypt`) prepared for air-gapped deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats (`2` call sites) via ComfyUI `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM checks.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable via `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Public sanitization**: 公开化元数据脱敏.
- **Built-in offline fallbacks**: none required.


</details>
