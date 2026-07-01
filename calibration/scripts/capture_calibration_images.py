import cv2
import numpy as np
import pyrealsense2 as rs
from pathlib import Path

SAVE_DIR = Path.home() / "calibration" / "dataset" / "images"
SAVE_DIR.mkdir(parents=True, exist_ok=True)

pipeline = rs.pipeline()
config = rs.config()

config.enable_stream(
    rs.stream.color,
    640,
    480,
    rs.format.bgr8,
    30
)

pipeline.start(config)

counter = 1

print("Press 's' to save image")
print("Press 'q' to quit")

while True:

    frames = pipeline.wait_for_frames()

    color_frame = frames.get_color_frame()

    if not color_frame:
        continue

    image = np.asanyarray(
        color_frame.get_data()
    )

    cv2.imshow(
        "Calibration Capture",
        image
    )

    key = cv2.waitKey(1)

    if key == ord("s"):

        filename = (
            SAVE_DIR /
            f"image_{counter:03d}.png"
        )

        cv2.imwrite(
            str(filename),
            image
        )

        print(
            f"Saved {filename}"
        )

        counter += 1

    elif key == ord("q"):
        break

pipeline.stop()

cv2.destroyAllWindows()
