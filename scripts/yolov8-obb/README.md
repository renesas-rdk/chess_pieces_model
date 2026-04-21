# YOLOv8-OBB Model Converter

**PyTorch to ONNX conversion with subgraph extraction for YOLOv8 oriented bounding box models**

This script converts a YOLOv8-OBB `.pt` model to ONNX and extracts the raw detection head outputs before post-processing. The generated `_cut.onnx` model is intended for downstream compilation and inference workflows that need direct head outputs instead of the full Ultralytics post-processing graph.

Reference: [How to convert yolov8_onnx models for V2H](https://github.com/renesas-rz/rzv_drp-ai_tvm/blob/main/docs/model_list/how_to_convert/How_to_convert_yolov8_onnx_models_V2H.md)

## Features

- Converts YOLOv8-OBB `.pt` models to ONNX using Ultralytics
- Uses ONNX opset 13
- Supports custom image sizes with a default of `640`
- Saves both the full exported ONNX model and a cut ONNX model
- Extracts raw OBB head outputs from all 3 detection scales

## Extracted Outputs

The script extracts **9 output nodes** from the YOLOv8-OBB head:

- `/model.22/cv3.0/cv3.0.2/Conv_output_0` - scale P3 box branch
- `/model.22/cv2.0/cv2.0.2/Conv_output_0` - scale P3 class branch
- `/model.22/cv3.1/cv3.1.2/Conv_output_0` - scale P4 box branch
- `/model.22/cv2.1/cv2.1.2/Conv_output_0` - scale P4 class branch
- `/model.22/cv3.2/cv3.2.2/Conv_output_0` - scale P5 box branch
- `/model.22/cv2.2/cv2.2.2/Conv_output_0` - scale P5 class branch
- `/model.22/cv4.0/cv4.0.2/Conv_output_0` - scale P3 angle branch
- `/model.22/cv4.1/cv4.1.2/Conv_output_0` - scale P4 angle branch
- `/model.22/cv4.2/cv4.2.2/Conv_output_0` - scale P5 angle branch

## Requirements

Use a recent Ultralytics release. The script source notes that **`ultralytics >= 8.4.6`** is required for reliable ONNX export and subgraph extraction.

```bash
pip install "ultralytics>=8.4.6"
pip install onnx
```

Install PyTorch separately if it is not already available in your environment.

## Usage

Run the converter in interactive mode:

```bash
python3 convert_and_cut_yolov8_obb_onnx.py
```

The script will prompt for:

1. Path to the YOLOv8-OBB `.pt` model
2. Image size, or press Enter to use `640`

## Example

```text
$ python3 convert_and_cut_yolov8_obb_onnx.py
Enter path to YOLOv8 OBB .pt file: /path/to/best.pt
Enter image size (default 640):
[INFO] Input directory: /path/to
[INFO] Model name: best
[INFO] Exporting YOLOv8 OBB to ONNX...
[INFO] ONNX file created: /path/to/best.onnx
[INFO] Extracting ONNX graph...
[SUCCESS] Cut model saved at: /path/to/best_cut.onnx

[SUCCESS] Conversion completed!
Original ONNX: /path/to/best.onnx
Cut ONNX: /path/to/best_cut.onnx
```

## Output Files

The script generates:

| File | Description |
|------|-------------|
| `{model_name}.onnx` | Full exported YOLOv8-OBB ONNX model |
| `{model_name}_cut.onnx` | Cut ONNX model containing raw OBB head outputs |

Use `{model_name}_cut.onnx` for the next compilation or deployment step when your pipeline expects raw head tensors.
