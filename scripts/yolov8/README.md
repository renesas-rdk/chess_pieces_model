# YOLOv8 Model Converter - PyTorch to ONNX with Subgraph Extraction

**RUHMI Compatible ONNX Converter for YOLOv8 Detection Models**

This script converts YOLOv8 PyTorch models (.pt) to ONNX format and extracts a specific subgraph containing the detection head outputs before post-processing, making it compatible with RUHMI inference pipeline.

## Features

- Converts YOLOv8 .pt models to ONNX format using Ultralytics API
- Extracts subgraph with raw detection outputs (bbox + class predictions)
- Supports custom image sizes (default: 640x640)
- Uses ONNX opset 13 for compatibility
- Outputs both full and cut ONNX models

## Output Structure

### Extracted Nodes
The script extracts **6 output nodes** from YOLOv8 detection head:

**3 Scale Levels (P3, P4, P5) for Multi-scale Detection:**
- `/model.22/cv2.0/cv2.0.2/Conv_output_0` - P3 bbox regression
- `/model.22/cv3.0/cv3.0.2/Conv_output_0` - P3 classification
- `/model.22/cv2.1/cv2.1.2/Conv_output_0` - P4 bbox regression  
- `/model.22/cv3.1/cv3.1.2/Conv_output_0` - P4 classification
- `/model.22/cv2.2/cv2.2.2/Conv_output_0` - P5 bbox regression
- `/model.22/cv3.2/cv3.2.2/Conv_output_0` - P5 classification

## Requirements

Install the required dependencies:

```bash
# Core dependencies
pip install ultralytics==8.3.146

# PyTorch (CPU version)
pip install torch==2.3.1+cpu torchvision==0.18.1+cpu -f https://download.pytorch.org/whl/torch_stable.html

# ONNX tools
pip install onnx==1.16.0 onnxruntime==1.20.1 onnxslim==0.1.34
```

## Usage

### Interactive Mode
```bash
python convert_and_cut_yolov8_detect_onnx.py
```

The script will prompt for:
1. **Path to YOLOv8 .pt model file**
2. **Desired image size** (optional, default: 640)

**Note:**
- Verify the .pt file path is correct and train from Ultralytics YOLOv8
- Ensure the file exists and is accessible

### Example Session
```
$ python3 convert_and_cut_yolov8_detect_onnx.py
Enter path to YOLOv8 .pt file: /path/to/export/yolov8l_chess_pieces.pt
Enter image size (default 640): 1024
[INFO] Input directory: /path/to/export
[INFO] Model name: yolov8l_chess_pieces
[INFO] Exporting YOLOv8 to ONNX...
...
[INFO] ONNX file created: /path/to/export/yolov8l_chess_pieces.onnx
[INFO] Extracting ONNX graph...
[SUCCESS] Cut model saved at: /path/to/export/yolov8l_chess_pieces_cut.onnx

[SUCCESS] Conversion completed!
Original ONNX: /path/to/export/yolov8l_chess_pieces.onnx
Cut ONNX: /path/to/export/yolov8l_chess_pieces_cut.onnx
```

The RZ/V2H ROS 2 package `rzv_chess_pieces_detection` uses an image size of
1024.

## Output Files

The script generates two ONNX files:

| File | Description | Use Case |
|------|-------------|----------|
| `{model_name}.onnx` | Full YOLOv8 model with post-processing | Standard inference |
| `{model_name}_cut.onnx` | **Cut model with raw outputs** | **RUHMI compatible inference** |

We will use the `{model_name}_cut.onnx` for RUHMI compilation and inference.

Please refer to [compilation/README.md](../../compilation/README.md) for the next compilation step.