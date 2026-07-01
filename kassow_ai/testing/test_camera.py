# test_camera.py

import pyrealsense2 as rs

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

print("Camera Started")

while True:

    frames = pipeline.wait_for_frames()

    color_frame = frames.get_color_frame()

    if color_frame:
        print("Frame Received")
        break

pipeline.stop()