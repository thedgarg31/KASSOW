import time
from collections import deque

import cv2
import numpy as np
import pyrealsense2 as rs
from ultralytics import YOLO


class Vision:

    def __init__(self):

        print("Loading YOLO...")

        self.model = YOLO("yolov8n-seg.pt")

        print("Starting RealSense...")

        self.pipeline = rs.pipeline()
        config = rs.config()

        config.enable_stream(
            rs.stream.color,
            640,
            480,
            rs.format.bgr8,
            30,
        )

        config.enable_stream(
            rs.stream.depth,
            640,
            480,
            rs.format.z16,
            30,
        )

        profile = self.pipeline.start(config)

        self.align = rs.align(rs.stream.color)

        color_profile = profile.get_stream(
            rs.stream.color
        ).as_video_stream_profile()

        self.intrinsics = color_profile.get_intrinsics()

        print("Vision ready.")

        self.latest_target = None
        self.last_detection_time = 0.0

        self.x_hist = deque(maxlen=10)
        self.y_hist = deque(maxlen=10)
        self.z_hist = deque(maxlen=10)

        self.last_print = time.time()

    def get_target(self):
        return self.latest_target

    def update(self):

        frames = self.pipeline.wait_for_frames()

        frames = self.align.process(frames)

        color_frame = frames.get_color_frame()
        depth_frame = frames.get_depth_frame()

        if not color_frame or not depth_frame:
            return None

        color_image = np.asanyarray(
            color_frame.get_data()
        )

        results = self.model(
            color_image,
            verbose=False,
        )
        if results[0].masks is None:
            cv2.imshow("Prototype Vision", color_image)
            cv2.waitKey(1)
            return True

        annotated = color_image.copy()

        for i, box in enumerate(results[0].boxes):

            cls = int(box.cls[0])

            label = self.model.names[cls]

            confidence = float(box.conf[0])

            if label != "bottle":
                continue

            if confidence < 0.40:
                continue

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # -----------------------------
            # Bounding box dimensions
            # -----------------------------
            width = x2 - x1
            height = y2 - y1

            # Original box center (debug only)
            bbox_center_x = (x1 + x2) // 2
            bbox_center_y = (y1 + y2) // 2

            # New grasp point (lower on bottle body)
            cx = x1 + width // 2
            cy = int(y1 + 0.65 * height)

            # -----------------------------
            # 5x5 Median Depth
            # -----------------------------
            depth_values = []

            for yy in range(cy - 2, cy + 3):
                for xx in range(cx - 2, cx + 3):

                    if xx < 0 or yy < 0:
                        continue

                    if xx >= 640 or yy >= 480:
                        continue

                    d = depth_frame.get_distance(xx, yy)

                    if d > 0:
                        depth_values.append(d)

            if len(depth_values) == 0:
                continue

            depth = float(np.median(depth_values))

            point = rs.rs2_deproject_pixel_to_point(
                self.intrinsics,
                [cx, cy],
                depth,
            )

            X = point[0]
            Y = point[1]
            Z = point[2]

            self.x_hist.append(X)
            self.y_hist.append(Y)
            self.z_hist.append(Z)

            X = float(np.mean(self.x_hist))
            Y = float(np.mean(self.y_hist))
            Z = float(np.mean(self.z_hist))

            self.latest_target = {
                "x": X,
                "y": Y,
                "z": Z,
                "cx": cx,
                "cy": cy,
                "confidence": confidence,
            }

            self.last_detection_time = time.time()

            if time.time() - self.last_print > 0.20:

                print(
                    f"Bottle  "
                    f"X={X:.3f} "
                    f"Y={Y:.3f} "
                    f"Z={Z:.3f}"
                )

                self.last_print = time.time()

            # -----------------------------
            # Draw Bounding Box
            # -----------------------------
            cv2.rectangle(
                annotated,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2,
            )

            # Blue = original center
            cv2.circle(
                annotated,
                (bbox_center_x, bbox_center_y),
                5,
                (255, 0, 0),
                -1,
            )

            # Red = grasp point
            cv2.circle(
                annotated,
                (cx, cy),
                6,
                (0, 0, 255),
                -1,
            )

            cv2.putText(
                annotated,
                f"X:{X:.2f}",
                (x1, y1 - 60),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2,
            )

            cv2.putText(
                annotated,
                f"Y:{Y:.2f}",
                (x1, y1 - 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2,
            )

            cv2.putText(
                annotated,
                f"Z:{Z:.2f}",
                (x1, y1 - 20),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0,255,0),
                2,
            )

            # Camera center
            cv2.circle(
                annotated,
                (320,240),
                4,
                (255,255,255),
                -1,
            )

            break

        # Forget target after 0.5 s
        if (
            self.latest_target is not None
            and time.time() - self.last_detection_time > 0.5
        ):
            self.latest_target = None

        cv2.imshow(
            "Prototype Vision",
            annotated,
        )

        key = cv2.waitKey(1)

        if key == 27:
            return False

        return True

    def stop(self):

        self.pipeline.stop()

        cv2.destroyAllWindows()


if __name__ == "__main__":

    vision = Vision()

    while True:

        if vision.update() is False:
            break

    vision.stop()
