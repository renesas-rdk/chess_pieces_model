# Chess Pieces Detection Model - RUHMI MPU DRP-AI3 Integration

A complete YOLOv8-based chess pieces detection model for Renesas DRP-AI hardware acceleration compiled with [RUHMI MPU DRP-AI3](https://github.com/renesas/ruhmi-mpu-drp-ai3) v3.0.0 for the RZ/V2H.

## Project Structure

```
chess_pieces_model/
├── README.md                                       # This file - Project overview
├── compilation/                                    # RUHMI MPU DRP-AI3 compilation
│   └── README.md                                   # Export, calibration and compile steps
├── dataset/                                        # Dataset utilities
│   ├── README.md                                   # Dataset documentation & info
│   └── generate_calib_dataset.py                   # Calibration data generator
├── models/                                         # Pre-trained models
│   ├── README.md                                   # Model specifications & usage
│   ├── yolov8l_chess_pieces.pt                     # PyTorch trained model
│   ├── yolov8l_chess_pieces.onnx                   # Full ONNX model (with post-processing)
│   └── yolov8l_chess_pieces_cut.onnx               # Cut ONNX model (raw outputs for DRP-AI compilation)
└── scripts/                                        # Model conversion utilities
    └── yolov8/
        ├── README.md                               # Conversion script documentation
        └── convert_and_cut_yolov8_detect_onnx.py   # PyTorch to ONNX converter & cutter
```

## Quick Start

### 1. Setup Environment
```bash
# Install dependencies
pip install ultralytics==8.3.146
pip install onnx==1.16.0 onnxruntime==1.20.1
pip install torch torchvision

# Clone the repository
git clone https://partnergitlab.renesas.solutions/sst1/industrial/ws078/ai/chess_pieces_model.git
```

### 2. Compile the Model

The model is compiled with the YOLOv8 FHD crop script of the `hand_models`
repository. Follow [compilation/README.md](compilation/README.md).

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
- [RUHMI MPU DRP-AI3](https://github.com/renesas/ruhmi-mpu-drp-ai3)

## License

This project follows the licensing terms of:
- Ultralytics YOLOv8 (AGPL-3.0)
- Renesas RUHMI MPU DRP-AI3 (Apache 2.0)