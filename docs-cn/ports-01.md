# ImageCrypt · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Decrypt (Batch)](#node-1) | `ImageDecryptBatch` | 2 / 0 | `IMAGE` |
| [Image Decrypt (File)](#node-2) | `ImageDecryptFromFile` | 2 / 0 | `IMAGE` |
| [Image Decrypt (Path/URL)](#node-3) | `ImageDecryptFromPath` | 2 / 0 | `IMAGE` |
| [Image Encrypt](#node-4) | `ImageEncrypt` | 5 / 2 | 执行终点 |

<a name="node-1"></a>

### Image Decrypt (Batch)

工作流标识 `ImageDecryptBatch`　·　菜单 `ImageCrypt`

![Image Decrypt (Batch) · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory` | `STRING` | 文本 |
| 必填 | `key` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### Image Decrypt (File)

工作流标识 `ImageDecryptFromFile`　·　菜单 `ImageCrypt`

![Image Decrypt (File) · 接线图](art/node-002.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `encrypted_file` | `COMBO` | 下拉选项 |
| 必填 | `key` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### Image Decrypt (Path/URL)

工作流标识 `ImageDecryptFromPath`　·　菜单 `ImageCrypt`

![Image Decrypt (Path/URL) · 接线图](art/node-003.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url_or_path` | `STRING` | 文本 |
| 必填 | `key` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### Image Encrypt

工作流标识 `ImageEncrypt`　·　菜单 `ImageCrypt`

![Image Encrypt · 接线图](art/node-004.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `encrypt` | `BOOLEAN` | 布尔值 |
| 必填 | `key` | `STRING` | 文本 |
| 必填 | `format` | `COMBO` | `PNG` / `JPEG` / `WEBP` / `GIF` |
| 必填 | `algorithm` | `COMBO` | 下拉选项 |
| 可选 | `filename_prefix` | `STRING` | 文本 |
| 可选 | `subfolder` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)
