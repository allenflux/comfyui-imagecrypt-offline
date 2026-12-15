# ImageCrypt

[简体中文](README.md) · English

## About

Encrypt generated images and decrypt selected files or entire batches for reuse in ComfyUI.

**Features**

- Encrypt images with AES-GCM or AES-CBC
- Work with PNG, JPEG, WebP and GIF images
- Decrypt a file, a path or an entire directory

<a name="catalog"></a>

[Browse all 4 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Decrypt a batch of images</summary>

Nodes · [Image Decrypt (Batch)](docs-en/ports-01.md#node-1)

![Decrypt a batch of images (Chinese diagram)](docs-cn/art/workflow.svg)

![Image Decrypt (Batch) wiring diagram](docs-cn/art/node-001.svg)

</details>

## ComfyUI workflow

Start with [Image Decrypt (Batch)](docs-en/ports-01.md#node-1).

1. Choose the encrypted image folder.
2. Enter the matching key.
3. Decrypt the image batch.
4. Connect the image processing branch.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-imagecrypt-offline@1.0.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Image Decrypt (Batch)`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [Original documentation](README.md#original)
