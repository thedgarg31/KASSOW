import cv2
import numpy as np
from pathlib import Path
from scipy.spatial.transform import Rotation as SciRot

# ============================================================
# CONFIG
# ============================================================

IMAGE_DIR = Path.home() / "calibration/dataset/images"
POSE_DIR  = Path.home() / "calibration/dataset/poses"
RESULT_DIR = Path.home() / "calibration/results"

RESULT_DIR.mkdir(exist_ok=True)

PATTERN_SIZE = (4, 4)      # inner corners
SQUARE_SIZE = 26.0         # mm

# RealSense intrinsics
fx = 612.478271484375
fy = 611.8876953125
cx = 325.8023376464844
cy = 239.77967834472656

camera_matrix = np.array([
    [fx, 0, cx],
    [0, fy, cy],
    [0, 0, 1]
], dtype=np.float64)

dist_coeffs = np.zeros((5,1))

# ============================================================
# CHECKERBOARD MODEL
# ============================================================

objp = np.zeros((PATTERN_SIZE[0] * PATTERN_SIZE[1], 3), np.float32)

objp[:, :2] = (
    np.mgrid[0:PATTERN_SIZE[0],
             0:PATTERN_SIZE[1]]
    .T.reshape(-1, 2)
)

objp *= SQUARE_SIZE

# ============================================================
# HELPERS
# ============================================================

def load_pose(filename):

    values = {}

    with open(filename, "r") as f:
        for line in f:

            parts = line.strip().split()

            if len(parts) == 2:
                values[parts[0]] = float(parts[1])

    x = values["X"]
    y = values["Y"]
    z = values["Z"]

    r = values["R"]
    p = values["P"]
    yaw = values["YAW"]

    return x, y, z, r, p, yaw


# ============================================================
# COLLECT DATA
# ============================================================

R_gripper2base = []
t_gripper2base = []

R_target2cam = []
t_target2cam = []

image_files = sorted(IMAGE_DIR.glob("*.png"))

print(f"\nFound {len(image_files)} images\n")

for image_file in image_files:

    idx = image_file.stem.split("_")[1]

    pose_file = POSE_DIR / f"pose_{idx}.txt"

    if not pose_file.exists():
        print("Missing:", pose_file)
        continue

    image = cv2.imread(str(image_file))

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    found, corners = cv2.findChessboardCorners(
        gray,
        PATTERN_SIZE
    )

    if not found:
        print("Checkerboard failed:", image_file.name)
        continue

    ok, rvec, tvec = cv2.solvePnP(
        objp,
        corners,
        camera_matrix,
        dist_coeffs
    )

    if not ok:
        continue

    R_tc, _ = cv2.Rodrigues(rvec)

    R_target2cam.append(R_tc)
    t_target2cam.append(tvec)

    x, y, z, roll, pitch, yaw = load_pose(pose_file)

    R_gb = SciRot.from_euler(
        'xyz',
        [roll, pitch, yaw],
        degrees=True
    ).as_matrix()

    t_gb = np.array([
        [x],
        [y],
        [z]
    ])

    R_gripper2base.append(R_gb)
    t_gripper2base.append(t_gb)

print(f"\nValid pairs: {len(R_gripper2base)}")

# ============================================================
# HAND-EYE CALIBRATION
# ============================================================

R_cam2gripper, t_cam2gripper = cv2.calibrateHandEye(
    R_gripper2base,
    t_gripper2base,
    R_target2cam,
    t_target2cam,
    method=cv2.CALIB_HAND_EYE_TSAI
)

T = np.eye(4)

T[:3, :3] = R_cam2gripper
T[:3, 3] = t_cam2gripper.flatten()

print("\n==============================")
print("CAMERA -> GRIPPER")
print("==============================\n")

print(T)

np.savetxt(
    RESULT_DIR / "camera_to_gripper.txt",
    T,
    fmt="%.8f"
)

print(
    "\nSaved:",
    RESULT_DIR / "camera_to_gripper.txt"
)
