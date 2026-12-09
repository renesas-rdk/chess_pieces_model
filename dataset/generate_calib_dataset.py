"""Pick a class-balanced calibration subset from a YOLO-format dataset split.

The DRP-AI Quantizer of RUHMI MPU DRP-AI3 needs 20 to 50 representative
images per class. Images are visited in a seeded random order and kept only
while they contain a class that has fewer than --per-class images so far.
"""
import argparse
import random
import shutil
from collections import Counter
from pathlib import Path

ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
ap.add_argument("split", type=Path, help="dataset split with images/ and labels/")
ap.add_argument("out", type=Path, help="output directory (must not exist)")
ap.add_argument("--per-class", type=int, default=30, help="images per class (default: 30)")
ap.add_argument("--seed", type=int, default=0, help="random seed (default: 0)")
a = ap.parse_args()

imgs = sorted(p for p in (a.split / "images").iterdir()
              if p.suffix.lower() in {".jpg", ".jpeg", ".png"})
random.Random(a.seed).shuffle(imgs)

count = Counter()
picked = []
for img in imgs:
    lbl = a.split / "labels" / (img.stem + ".txt")
    if not lbl.exists():
        continue
    classes = {int(l.split()[0]) for l in lbl.read_text().splitlines() if l.strip()}
    if any(count[c] < a.per_class for c in classes):
        picked.append(img)
        count.update(classes)

a.out.mkdir(parents=True, exist_ok=False)
for img in picked:
    shutil.copy2(img, a.out / img.name)
print(f"{len(picked)} images -> {a.out}")
print("images per class:", dict(sorted(count.items())))
short = [c for c, n in count.items() if n < a.per_class]
if short:
    print("classes below target (not enough images):", short)
