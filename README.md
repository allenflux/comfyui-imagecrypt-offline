<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="ImageCrypt · 加密保存成图并批量解密图像素材"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a></p>

加密保存生成的图片，并从文件或路径读取加密素材进行解密。需要把多张图片送回工作流时，可使用批量解密节点。

## 使用示例

![选择加密图片目录 → 填入对应密钥 → 批量解密图片 → 接入图像处理分支](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.5**　·　**4** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-imagecrypt-offline@1.0.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **Image Decrypt (Batch)**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Decrypt (Batch)](docs-cn/ports-01.md#node-1) | `ImageDecryptBatch` | 2 / 0 | `IMAGE` |
| [Image Decrypt (File)](docs-cn/ports-01.md#node-2) | `ImageDecryptFromFile` | 2 / 0 | `IMAGE` |
| [Image Decrypt (Path/URL)](docs-cn/ports-01.md#node-3) | `ImageDecryptFromPath` | 2 / 0 | `IMAGE` |
| [Image Encrypt](docs-cn/ports-01.md#node-4) | `ImageEncrypt` | 5 / 2 | 执行终点 |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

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
