import cv2
import numpy as np
import pyrealsense2 as rs

PATTERN_SIZE = (4, 4)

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

print("Press q to quit")

while True:

    frames = pipeline.wait_for_frames()

    color_frame = frames.get_color_frame()

    if not color_frame:
        continue

    image = np.asanyarray(
        color_frame.get_data()
    )

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    found, corners = cv2.findChessboardCorners(
        gray,
        PATTERN_SIZE
    )

    if found:

        cv2.drawChessboardCorners(
            image,
            PATTERN_SIZE,
            corners,
            found
        )

        cv2.putText(
            image,
            "CHECKERBOARD FOUND",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow(
        "Checkerboard Detection",
        image
    )

    key = cv2.waitKey(1)

    if key == ord("q"):
        break

pipeline.stop()

cv2.destroyAllWindows()
