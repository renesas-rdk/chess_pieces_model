# Select random image for calibration purpose with RUHMI toolchain
import os
import random
import shutil

# Source folder
src_folder = "<YOUR-PATH>/ChessPiecesdetection.v*i.yolov8/train/images"

# Default destination folder (create if not exists)
dst_folder = "./yolov8_chess_pieces_calib_dataset"
os.makedirs(dst_folder, exist_ok=True)

# List all JPG images
all_images = [f for f in os.listdir(src_folder) if f.lower().endswith(".jpg")]

# Select 200 random images, can be changed
selected_images = random.sample(all_images, 200)

# Copy them to destination folder
for img in selected_images:
    shutil.copy(os.path.join(src_folder, img), os.path.join(dst_folder, img))

print("Select data completed!")