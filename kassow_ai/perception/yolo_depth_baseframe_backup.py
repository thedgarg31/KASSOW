from collections import deque
import pyrealsense2 as rs
import numpy as np
import cv2
import time
from ultralytics import YOLO

# =====================================
# LOAD YOLO MODEL
# =====================================

model = YOLO("yolo11n.pt")
# Later you can try:
# model = YOLO("../models/yolo11s.pt")

# =====================================
# REALSENSE SETUP
# =====================================

pipeline = rs.pipeline()
config = rs.config()

config.enable_stream(
    rs.stream.depth,
    640,
    480,
    rs.format.z16,
    30
)

config.enable_stream(
    rs.stream.color,
    640,
    480,
    rs.format.bgr8,
    30
)

pipeline.start(config)

# =====================================
# CAMERA INTRINSICS
# =====================================

profile = pipeline.get_active_profile()

depth_stream = profile.get_stream(
    rs.stream.depth
)

intrinsics = (
    depth_stream
    .as_video_stream_profile()
    .get_intrinsics()
)

# =====================================
# SMOOTHING BUFFERS
# =====================================

x_history = deque(maxlen=20)
y_history = deque(maxlen=20)
z_history = deque(maxlen=20)

# =====================================
# TRACKING MEMORY
# =====================================

last_detection_time = 0
last_box = None
last_position = None
last_conf = 0

# =====================================
# PRINT TIMER
# =====================================

last_print_time = 0

# =====================================
# WINDOW
# =====================================

window_name = "Bottle Detection + Stable 3D Coordinates"

cv2.namedWindow(
    window_name,
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    window_name,
    1400,
    900
)

try:

    while True:

        try:

            frames = pipeline.wait_for_frames(
                timeout_ms=10000
            )

        except RuntimeError:

            print(
                "No frame received from RealSense"
            )

            continue

        depth_frame = frames.get_depth_frame()
        color_frame = frames.get_color_frame()

        if not depth_frame or not color_frame:
            continue

        frame = np.asanyarray(
            color_frame.get_data()
        )

        # =====================================
        # YOLO DETECTION
        # =====================================

        results = model(
            frame,
            imgsz=640,
            conf=0.20,
            verbose=False
        )

        annotated = frame.copy()

        bottle_found = False

        # =====================================
        # PROCESS DETECTIONS
        # =====================================

        for box in results[0].boxes:

            x1, y1, x2, y2 = map(
                int,
                box.xyxy[0]
            )

            cls = int(box.cls[0])

            conf = float(box.conf[0])

            label = model.names[cls]

            if label != "bottle":
                continue

            bottle_found = True

            # =====================================
            # CENTER POINT
            # =====================================

            cx = (x1 + x2) // 2
            cy = (y1 + y2) // 2

            # =====================================
            # DEPTH ROI
            # =====================================

            depth_values = []

            for dx in range(-2, 3):
                for dy in range(-2, 3):

                    px = cx + dx
                    py = cy + dy

                    if px < 0 or py < 0:
                        continue

                    if px >= 640 or py >= 480:
                        continue

                    d = depth_frame.get_distance(
                        px,
                        py
                    )

                    if d > 0:
                        depth_values.append(d)

            if len(depth_values) == 0:
                continue

            distance = np.median(
                depth_values
            )

            # =====================================
            # PIXEL TO 3D
            # =====================================

            point_3d = rs.rs2_deproject_pixel_to_point(
                intrinsics,
                [cx, cy],
                distance
            )

            X = point_3d[0]
            Y = point_3d[1]
            Z = point_3d[2]

            # =====================================
            # SMOOTHING
            # =====================================

            x_history.append(X)
            y_history.append(Y)
            z_history.append(Z)

            X_smooth = np.mean(x_history)
            Y_smooth = np.mean(y_history)
            Z_smooth = np.mean(z_history)

            position = {
                "x": float(X_smooth),
                "y": float(Y_smooth),
                "z": float(Z_smooth)
            }

            # =====================================
            # SAVE LAST VALID DETECTION
            # =====================================

            last_box = (x1, y1, x2, y2)
            last_position = position
            last_conf = conf
            last_detection_time = time.time()

            # =====================================
            # DRAW BOX
            # =====================================

            cv2.rectangle(
                annotated,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.circle(
                annotated,
                (cx, cy),
                5,
                (0, 0, 255),
                -1
            )

            cv2.putText(
                annotated,
                f"Bottle Conf:{conf:.2f}",
                (x1, y1 - 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            cv2.putText(
                annotated,
                f"X:{X_smooth:.2f} "
                f"Y:{Y_smooth:.2f} "
                f"Z:{Z_smooth:.2f}",
                (x1, y1 - 15),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

            current_time = time.time()

            if current_time - last_print_time > 1:

                print(
                    f"Bottle | "
                    f"X={X_smooth:.3f}m "
                    f"Y={Y_smooth:.3f}m "
                    f"Z={Z_smooth:.3f}m"
                )

                print(position)

                last_print_time = current_time

        # =====================================
        # TRACKED BOTTLE DISPLAY
        # =====================================

        if (
            not bottle_found
            and last_box is not None
            and time.time() - last_detection_time < 1.0
        ):

            x1, y1, x2, y2 = last_box

            cv2.rectangle(
                annotated,
                (x1, y1),
                (x2, y2),
                (0, 255, 255),
                2
            )

            cv2.putText(
                annotated,
                f"Bottle (Tracked) {last_conf:.2f}",
                (x1, y1 - 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            if last_position:

                cv2.putText(
                    annotated,
                    f"X:{last_position['x']:.2f} "
                    f"Y:{last_position['y']:.2f} "
                    f"Z:{last_position['z']:.2f}",
                    (x1, y1 - 15),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

        # =====================================
        # SHOW WINDOW
        # =====================================

        cv2.imshow(
            window_name,
            annotated
        )

        key = cv2.waitKey(1)

        if key == ord('q') or key == 27:
            break

finally:

    pipeline.stop()
    cv2.destroyAllWindows()
