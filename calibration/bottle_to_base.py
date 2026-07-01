import numpy as np
from scipy.spatial.transform import Rotation as R

# ---------- Camera -> Gripper ----------
T_cam_gripper = np.loadtxt(
    "/home/uzi/calibration/results/camera_to_gripper.txt"
)

# Example bottle point from YOLO+Depth
bottle_cam = np.array([
    20.0,   # mm
    0.0,
    350.0,
    1.0
])

# ---------- Example TCP pose ----------
tcp_pos = np.array([
    631.7357,
    -172.2897,
    602.5627
])

tcp_rot_deg = np.array([
    173.3244,
    -3.6483,
    -110.2788
])

# Euler -> rotation matrix
R_base_gripper = R.from_euler(
    "xyz",
    tcp_rot_deg,
    degrees=True
).as_matrix()

T_base_gripper = np.eye(4)
T_base_gripper[:3,:3] = R_base_gripper
T_base_gripper[:3,3] = tcp_pos

# Camera -> Gripper
bottle_gripper = T_cam_gripper @ bottle_cam

# Gripper -> Base
bottle_base = T_base_gripper @ bottle_gripper

print("Bottle camera:")
print(bottle_cam[:3])

print()
print("Bottle gripper:")
print(bottle_gripper[:3])

print()
print("Bottle base:")
print(bottle_base[:3])
