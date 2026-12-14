# comfyui-imagecrypt · 接线图册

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

```mermaid
flowchart LR
    N["Image Decrypt (Batch)"]
    A["directory · STRING<br/>key · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `directory` | `STRING` | 文本 |
| 必填 | `key` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### Image Decrypt (File)

工作流标识 `ImageDecryptFromFile`　·　菜单 `ImageCrypt`

```mermaid
flowchart LR
    N["Image Decrypt (File)"]
    A["encrypted_file · COMBO<br/>key · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `encrypted_file` | `COMBO` | 下拉选项 |
| 必填 | `key` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-3"></a>

### Image Decrypt (Path/URL)

工作流标识 `ImageDecryptFromPath`　·　菜单 `ImageCrypt`

```mermaid
flowchart LR
    N["Image Decrypt (Path/URL)"]
    A["url_or_path · STRING<br/>key · STRING"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `url_or_path` | `STRING` | 文本 |
| 必填 | `key` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### Image Encrypt

工作流标识 `ImageEncrypt`　·　菜单 `ImageCrypt`

```mermaid
flowchart LR
    N["Image Encrypt"]
    A["image · IMAGE<br/>encrypt · BOOLEAN<br/>key · STRING<br/>format · COMBO<br/>另有 1 项"] -->|必填| N
    B["filename_prefix · STRING<br/>subfolder · STRING"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
