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

`generate_calib_dataset.py` picks the calibration images for the RUHMI MPU
DRP-AI3 quantization (see [compilation](../compilation/README.md)). The
DRP-AI Quantizer needs 20 to 50 representative images per class, so the
script keeps a class-balanced subset of the training split instead of
copying random images.

### What it does:
1. **Shuffles** the images of the split with a fixed seed
2. **Keeps** an image while one of its labeled classes has fewer than
   `--per-class` images so far
3. **Copies** the kept images to the output directory

With `--per-class 30` it keeps about 140 of the training images.

## Usage

```bash
python3 generate_calib_dataset.py <dataset>/train <output dir> --per-class 30
```

`<dataset>/train` must contain the `images/` and `labels/` directories. The
output directory must not exist yet.
