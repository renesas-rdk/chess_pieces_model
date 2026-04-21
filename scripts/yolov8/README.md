# YOLOv8 Model Converter - PyTorch to ONNX with Subgraph Extraction

**RUHMI Compatible ONNX Converter for YOLOv8 Detection Models**

This script converts YOLOv8 PyTorch models (.pt) to ONNX format and extracts a specific subgraph containing the detection head outputs before post-processing, making it compatible with RUHMI inference pipeline.

Reference: [How to convert yolov8_onnx models for V2H](https://github.com/renesas-rz/rzv_drp-ai_tvm/blob/main/docs/model_list/how_to_convert/How_to_convert_yolov8_onnx_models_V2H.md)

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
root@drp-ai_tvm:/drp-ai_tvm# python3 /drp-ai_tvm/data/yolov8/scripts/convert_and_cut_yolov8_onnx.py
Enter path to YOLOv8 .pt file: /drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.pt
Enter image size (default 640): 
[INFO] Input directory: /drp-ai_tvm/data/model_zoo/yolov8_chesspieces
[INFO] Model name: best
[INFO] Exporting YOLOv8 to ONNX...
Ultralytics 8.3.163 🚀 Python-3.10.12 torch-2.3.1+cpu CPU (13th Gen Intel Core(TM) i7-13700)
Model summary (fused): 112 layers, 43,615,860 parameters, 0 gradients, 164.9 GFLOPs

PyTorch: starting from '/drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.pt' with input shape (1, 3, 640, 640) BCHW and output shape(s) (1, 16, 8400) (83.6 MB)

ONNX: starting export with onnx 1.16.0 opset 13...
ONNX: slimming with onnxslim 0.1.80...
ONNX: export success ✅ 2.3s, saved as '/drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.onnx' (166.7 MB)

Export complete (3.2s)
Results saved to /drp-ai_tvm/data/model_zoo/yolov8_chesspieces
Predict:         yolo predict task=detect model=/drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.onnx imgsz=640  
Validate:        yolo val task=detect model=/drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.onnx imgsz=640 data=/home/rvc/ai_ws/ros-workspace/NewYOLOv8Chess/data.yaml  
Visualize:       https://netron.app
[INFO] ONNX file created: /drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.onnx
[INFO] Extracting ONNX graph...
[SUCCESS] Cut model saved at: /drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best_cut.onnx

[SUCCESS] Conversion completed!
Original ONNX: /drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best.onnx
Cut ONNX: /drp-ai_tvm/data/model_zoo/yolov8_chesspieces/best_cut.onnx
root@drp-ai_tvm:/drp-ai_tvm# 
```

## Output Files

The script generates two ONNX files:

| File | Description | Use Case |
|------|-------------|----------|
| `{model_name}.onnx` | Full YOLOv8 model with post-processing | Standard inference |
| `{model_name}_cut.onnx` | **Cut model with raw outputs** | **RUHMI compatible inference** |

We will use the `{model_name}_cut.onnx` for RUHMI compilation and inference.

Please refer to the [compile_model_quant_yolov8_detect.py](../compilation/compile_model_quant_yolov8_detect.py) for next compilation step.