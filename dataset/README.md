# Chess Pieces Detection Dataset - Calibration Data Generator

## Dataset Information

**Source:** [Chess Pieces Detection Dataset](https://universe.roboflow.com/chesspiecesdetection-0jtv2/chess-pieces-detection-fodlf) from Roboflow Universe

Please download it as YOLOv8 format.

### Dataset Details
- **Classes:** 12 chess piece types
  - Black pieces: Bishop, King, Knight, Pawn, Queen, Rook
  - White pieces: Bishop, King, Knight, Pawn, Queen, Rook
- **Format:** YOLO format annotations
- **Images:** High-quality chess board photographs
- **Use Case:** Chess piece detection and recognition

## Script Purpose

This script generates a **calibration dataset** for model quantization by randomly sampling images from the training set.

### What it does:
1. **Scans** the training images directory for JPG files
2. **Randomly selects** 200 images from the training set
3. **Copies** selected images to a calibration dataset folder
4. **Creates** a representative subset for quantization calibration

## Usage

```python
# Update the path to the src and dst of dataset in the script before running
python generate_calib_dataset.py
```