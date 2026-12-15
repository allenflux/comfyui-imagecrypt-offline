# ImageCrypt · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Decrypt (Batch)](#node-1) | `ImageDecryptBatch` | 2 / 0 | `IMAGE` |
| [Image Decrypt (File)](#node-2) | `ImageDecryptFromFile` | 2 / 0 | `IMAGE` |
| [Image Decrypt (Path/URL)](#node-3) | `ImageDecryptFromPath` | 2 / 0 | `IMAGE` |
| [Image Encrypt](#node-4) | `ImageEncrypt` | 5 / 2 | Output node |

<a name="node-1"></a>

### Image Decrypt (Batch)

Workflow ID `ImageDecryptBatch` · Menu `ImageCrypt`

![Image Decrypt (Batch) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `directory` | `STRING` | Text |
| Required | `key` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-2"></a>

### Image Decrypt (File)

Workflow ID `ImageDecryptFromFile` · Menu `ImageCrypt`

![Image Decrypt (File) · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `encrypted_file` | `COMBO` | Dropdown |
| Required | `key` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-3"></a>

### Image Decrypt (Path/URL)

Workflow ID `ImageDecryptFromPath` · Menu `ImageCrypt`

![Image Decrypt (Path/URL) · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `url_or_path` | `STRING` | Text |
| Required | `key` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-4"></a>

### Image Encrypt

Workflow ID `ImageEncrypt` · Menu `ImageCrypt`

![Image Encrypt · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `encrypt` | `BOOLEAN` | Boolean |
| Required | `key` | `STRING` | Text |
| Required | `format` | `COMBO` | `PNG` / `JPEG` / `WEBP` / `GIF` |
| Required | `algorithm` | `COMBO` | Dropdown |
| Optional | `filename_prefix` | `STRING` | Text |
| Optional | `subfolder` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md)
