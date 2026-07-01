import cv2
from pathlib import Path

PATTERN_SIZE = (4, 4)

IMAGE_DIR = Path.home() / "calibration" / "dataset" / "images"

good = 0
bad = 0

for image_file in sorted(IMAGE_DIR.glob("*.png")):

    image = cv2.imread(str(image_file))

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    found, corners = cv2.findChessboardCorners(
        gray,
        PATTERN_SIZE
    )

    if found:
        print(f"[OK]   {image_file.name}")
        good += 1
    else:
        print(f"[FAIL] {image_file.name}")
        bad += 1

print()
print(f"GOOD : {good}")
print(f"BAD  : {bad}")
