# YOLOv8 Chess Pieces Model Compilation

Compile the YOLOv8l chess pieces model for the RZ/V2H DRP-AI with
[RUHMI MPU DRP-AI3](https://github.com/renesas/ruhmi-mpu-drp-ai3) v3.0.0.
The result is the `yolov8l_chess_pieces` model directory of the
`rzv_chess_pieces_detection` ROS 2 package.

> **Note:** Earlier versions of this repository compiled the model with
> DRP-AI TVM (`compile_model_quant_yolov8_detect.py`). RUHMI MPU DRP-AI3
> replaces it, and the DRP-AI TVM script was removed.

## Prerequisites

- RUHMI MPU DRP-AI3 set up in the RZ/V2H RDK Docker container, as described
  in the "Set Up RUHMI MPU DRP-AI3" page of the DRP-AI chapter of the RZ/V2H
  RDK documentation. Load its environment in your shell:

  ```bash
  source ruhmi-env
  ```

- The `hand_models` repository. Its
  `compilation/compile_onnx_model_quant_yolov8_fhd_crop.py` script compiles
  YOLOv8 detection models, including this one. See
  `hand_models/compilation/tutorial_model_compilation.md` for how the scripts
  work.

Set the paths used below:

```bash
export CHESS_PIECES_MODELS_PATH=/path/to/chess_pieces_model
export HAND_MODELS_DIR=/path/to/hand_models
export CHESS_EXPORT_DIR=/path/to/export
```

## 1. Export the Cut ONNX Model

`models/yolov8l_chess_pieces_cut.onnx` is already exported with the 1024 x 1024
input that the ROS 2 node uses (it crops a square region of the camera frame
and resizes it to 1024 x 1024). Export it again only after retraining
(see [scripts/yolov8](../scripts/yolov8/README.md)):

```bash
mkdir -p $CHESS_EXPORT_DIR
cp $CHESS_PIECES_MODELS_PATH/models/yolov8l_chess_pieces.pt $CHESS_EXPORT_DIR/
printf '%s\n%s\n' $CHESS_EXPORT_DIR/yolov8l_chess_pieces.pt 1024 | \
    python3 $CHESS_PIECES_MODELS_PATH/scripts/yolov8/convert_and_cut_yolov8_detect_onnx.py
```

This writes `$CHESS_EXPORT_DIR/yolov8l_chess_pieces_cut.onnx`. The commands
below use the stored model; replace its path with this file after an export.

## 2. Select the Calibration Images

Pick 20 to 50 images per class from the training split of the chess pieces
dataset (see [dataset](../dataset/README.md)):

```bash
python3 $CHESS_PIECES_MODELS_PATH/dataset/generate_calib_dataset.py \
    <dataset>/train $CHESS_EXPORT_DIR/calib --per-class 30
```

## 3. Compile the Model

Copy the compile script to the RUHMI tutorials directory and run it there:

```bash
cp $HAND_MODELS_DIR/compilation/compile_onnx_model_quant_yolov8_fhd_crop.py \
    $REPO_ROOT/tutorials/
cd $REPO_ROOT/tutorials

python3 compile_onnx_model_quant_yolov8_fhd_crop.py \
    $CHESS_PIECES_MODELS_PATH/models/yolov8l_chess_pieces_cut.onnx \
    -o $CHESS_EXPORT_DIR/yolov8l_chess_pieces \
    -t $SDK -d $TRANSLATOR -c $QUANTIZER \
    -s 1,3,1024,1024 \
    --norm_mean [0,0,0] \
    --norm_std [1,1,1] \
    --images $CHESS_EXPORT_DIR/calib/ \
    -p "--opts max_intermediate_outputs 10"
```

- The model takes RGB input in the range [0, 1], so the normalization is
  `--norm_mean [0,0,0] --norm_std [1,1,1]`.
- `-p "--opts max_intermediate_outputs 10"` limits the memory that the DRP-AI
  Quantizer uses at a 1024 x 1024 input.

## 4. Install the Model

Copy the runtime files of `$CHESS_EXPORT_DIR/yolov8l_chess_pieces` to
`rzv_chess_pieces_detection/config/models/yolov8l_chess_pieces/`:

- Top level: `addr_map.txt`, `data_in_list.txt`, `data_out_list.txt`,
  `drp_param_info.txt`, `prepost_auto.yaml`, and the `.bin` and `.mem` files.
- `preprocess/`: `addr_map.txt`, `drp_param_info.txt`, and the `.bin` and
  `.mem` files.

The model needs a device tree that reserves 1 GB of memory for the DRP-AI.
