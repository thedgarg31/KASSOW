import pyrealsense2 as rs

ctx = rs.context()
devices = ctx.query_devices()

print("Connected Devices:")

for dev in devices:
    print(dev.get_info(rs.camera_info.name))