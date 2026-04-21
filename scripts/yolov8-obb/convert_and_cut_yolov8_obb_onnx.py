# Must use the latest version of ultralytics (>=8.4.6) to ensure onnx export and subgraph extraction work correctly.

import os
import sys
import shutil
import onnx
from ultralytics import YOLO

def main():
    pt_path = input("Enter path to YOLOv8 OBB .pt file: ").strip()
    img_size = input("Enter image size (default 640): ").strip()
    img_size = int(img_size) if img_size else 640

    if not os.path.isfile(pt_path):
        print(f"[ERROR] File not found: {pt_path}")
        sys.exit(1)

    # Get the directory where the input .pt file is located
    input_dir = os.path.dirname(os.path.abspath(pt_path))
    model_name = os.path.splitext(os.path.basename(pt_path))[0]

    print(f"[INFO] Input directory: {input_dir}")
    print(f"[INFO] Model name: {model_name}")

    # ===== Export ONNX =====
    print("[INFO] Exporting YOLOv8 OBB to ONNX...")
    model = YOLO(pt_path)
    model.export(format="onnx", opset=13, imgsz=img_size)

    # ONNX file is created in the same directory as .pt file
    onnx_file = os.path.join(input_dir, model_name + ".onnx")
    if not os.path.isfile(onnx_file):
        print(f"[ERROR] ONNX file not generated: {onnx_file}")
        sys.exit(1)

    print(f"[INFO] ONNX file created: {onnx_file}")

    # ===== Extract subgraph =====
    cut_onnx = os.path.join(input_dir, model_name + "_cut.onnx")

    input_names = ["images"]
    output_names = [
        "/model.22/cv3.0/cv3.0.2/Conv_output_0",
        "/model.22/cv2.0/cv2.0.2/Conv_output_0",
        "/model.22/cv3.1/cv3.1.2/Conv_output_0",
        "/model.22/cv2.1/cv2.1.2/Conv_output_0",
        "/model.22/cv3.2/cv3.2.2/Conv_output_0",
        "/model.22/cv2.2/cv2.2.2/Conv_output_0",
        "/model.22/cv4.0/cv4.0.2/Conv_output_0",
        "/model.22/cv4.1/cv4.1.2/Conv_output_0",
        "/model.22/cv4.2/cv4.2.2/Conv_output_0",
    ]

    print("[INFO] Extracting ONNX graph...")
    try:
        onnx.utils.extract_model(onnx_file, cut_onnx, input_names, output_names)
        print(f"[SUCCESS] Cut model saved at: {cut_onnx}")
    except Exception as e:
        print(f"[ERROR] Failed to extract subgraph: {e}")
        print(f"[INFO] Original ONNX model available at: {onnx_file}")
        return

    print(f"\n[SUCCESS] Conversion completed!")
    print(f"Original ONNX: {onnx_file}")
    print(f"Cut ONNX: {cut_onnx}")

if __name__ == "__main__":
    main()