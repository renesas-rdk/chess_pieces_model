# Chess Pieces Detection Model - RUHMI (DRP-AI TVM) Integration

A complete YOLOv8-based chess pieces detection model for Renesas DRP-AI hardware acceleration using RUHMI (DRP-AI TVM) compilation framework.

## Project Structure

```
chess_pieces_model/
├── README.md                                       # This file - Project overview
├── compilation/                                    # DRP-AI TVM compilation
│   └── compile_model_quant_yolov8_detect.py        # RUHMI quantization & compilation script
├── dataset/                                        # Dataset utilities
│   ├── README.md                                   # Dataset documentation & info
│   └── generate_calib_dataset.py                   # Calibration data generator
├── models/                                         # Pre-trained models
│   ├── README.md                                   # Model specifications & usage
│   ├── yolov8l_chess_pieces.pt                     # PyTorch trained model
│   ├── yolov8l_chess_pieces.onnx                   # Full ONNX model (with post-processing)
│   └── yolov8l_chess_pieces_cut.onnx               # Cut ONNX model (raw outputs for DRP-AI compilation)
└── scripts/                                        # Model conversion utilities
    ├── README.md                                   # Conversion scripts documentation
    └── convert_and_cut_yolov8_detect_onnx.py       # PyTorch to ONNX converter & cutter
```

## Quick Start

### 1. Setup Environment
```bash
# Install dependencies
pip install ultralytics==8.3.146
pip install onnx==1.16.0 onnxruntime==1.20.1
pip install torch torchvision

# Navigate to project directory
cd /drp-ai_tvm/
git clone https://partnergitlab.renesas.solutions/sst1/industrial/ws078/ai/chess_pieces_model.git
```

## Model Information

### Chess Pieces Classes (12 classes)
| Class ID | Piece | Color | Description |
|----------|-------|-------|-------------|
| 0-5 | Bishop, King, Knight, Pawn, Queen, Rook | Black | Black chess pieces |
| 6-11 | Bishop, King, Knight, Pawn, Queen, Rook | While | White chess pieces |

### Standard Workflow

![Standard Workflow](.doc/flow.png)

## References

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Renesas DRP-AI](https://www.renesas.com/us/en/products/microcontrollers-microprocessors/rz-mpus/drp-ai)
- [Chess Dataset](https://universe.roboflow.com/chesspiecesdetection-0jtv2/chess-pieces-detection-fodlf)
- [RUHMI Documentation](https://renesas-rz.github.io/rzv_drp-ai_tvm/)

## License

This project follows the licensing terms of:
- Ultralytics YOLOv8 (AGPL-3.0)
- Renesas DRP-AI TVM (Apache 2.0)