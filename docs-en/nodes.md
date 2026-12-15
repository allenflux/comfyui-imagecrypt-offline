# ImageCrypt · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### ImageCrypt

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Decrypt (Batch)](ports-01.md#node-1) | `ImageDecryptBatch` | 2 / 0 | `IMAGE` |
| [Image Decrypt (File)](ports-01.md#node-2) | `ImageDecryptFromFile` | 2 / 0 | `IMAGE` |
| [Image Decrypt (Path/URL)](ports-01.md#node-3) | `ImageDecryptFromPath` | 2 / 0 | `IMAGE` |
| [Image Encrypt](ports-01.md#node-4) | `ImageEncrypt` | 5 / 2 | Output node |
