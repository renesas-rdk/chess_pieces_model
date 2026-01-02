# YOLOv8 Model Compilation and Quantization

This script compiles and quantizes YOLOv8 detection models for deployment on RZ/V AI hardware using the RZ/V AI Toolchain.

## Prerequisites

### Environment
- **Docker Container**: `rzv_ai_toolchain_docker`
- **Required Tools**: RZ/V AI Toolchain with DRP-AI TVM support

## Usage

### Basic Command
Please copy this script to the `/drp-ai_tvm/tutorials` first.

```bash
# Create ENV variable for easy to use
# For example: export CHESS_PIECES_MODELS_PATH=/drp-ai_tvm/chess_pieces_model
export CHESS_PIECES_MODELS_PATH=<path_to_chess_pieces_model>

cp $CHESS_PIECES_MODELS_PATH/compilation/compile_model_quant_yolov8_detect.py /drp-ai_tvm/tutorials

# Then change the workspace to /drp-ai_tvm/tutorials
cd /drp-ai_tvm/tutorials
```

Start compiling the model:

```bash
python3 compile_model_quant_yolov8_detect.py \
    $CHESS_PIECES_MODELS_PATH/models/yolov8l_chess_pieces_cut.onnx \
    -o yolov8l_chess_pieces \
    -t $SDK \
    -d $TRANSLATOR \
    -c $QUANTIZER \
    -s 1,3,640,640 \
    -v 100 \
    --images $CHESS_PIECES_MODELS_PATH/dataset/yolov8_chess_pieces_calib_dataset
```