# YOLOv8 Model Collection

This repository contains three YOLOv8 models in different formats for various deployment scenarios.

## Models Overview

| Model | Format | Description |
|-------|--------|-------------|
| `yolov8l_chess_pieces.pt` | PyTorch | Original trained model |
| `yolov8l_chess_pieces.onnx` | ONNX | Full model with post-processing |
| `yolov8l_chess_pieces_cut.onnx` | ONNX | Raw outputs (no post-processing) |

## How to retrain

- Install `ultralytics`: `pip install ultralytics`
- Use the following Python script for training:

```python
from ultralytics import YOLO

# Loading pre-trained model
# Can select between: yolov8n.pt yolov8s.pt yolov8m.pt yolov8l.pt yolov8x.pt
model = YOLO('yolov8l.pt')

# Display model information
model.info()

# Download the dataset first, then edit path in the ChessPiecesdetection.v*i.yolov8/data.yaml like the following content:

# train: ./train/images
# val: ./valid/images
# test: ./test/images

# Train the model with 500 epochs and set the input image size is 640x640
# The number of epochs and other Ultralytics parameter can be changed to adapt to your requirements
results = model.train(data="<path-to-the-dataset-folder>/ChessPiecesdetection.v*i.yolov8/data.yaml", epochs=500, imgsz=640)
```