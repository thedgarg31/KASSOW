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

print("Starting camera...")

pipeline.start(config)

print("Waiting for frame...")

frames = pipeline.wait_for_frames()

print("Frame received!")

pipeline.stop()
