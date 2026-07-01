import cv2
import numpy as np
import pyrealsense2 as rs
import rclpy

from pathlib import Path
from rclpy.node import Node
from kr_msgs.msg import SystemState


IMAGE_DIR = Path.home() / "calibration" / "dataset" / "images"
POSE_DIR  = Path.home() / "calibration" / "dataset" / "poses"

IMAGE_DIR.mkdir(parents=True, exist_ok=True)
POSE_DIR.mkdir(parents=True, exist_ok=True)


class RobotStateSubscriber(Node):

    def __init__(self):
        super().__init__("robot_state_subscriber")

        self.pos = None
        self.rot = None

        self.subscription = self.create_subscription(
            SystemState,
            "/kr/system/state",
            self.callback,
            10
        )

    def callback(self, msg):

        self.pos = [
            msg.pos[0],
            msg.pos[1],
            msg.pos[2]
        ]

        self.rot = [
            msg.rot[0],
            msg.rot[1],
            msg.rot[2]
        ]


def get_next_index():

    existing = []

    for f in IMAGE_DIR.glob("image_*.png"):

        try:
            idx = int(
                f.stem.split("_")[1]
            )

            existing.append(idx)

        except:
            pass

    if len(existing) == 0:
        return 0

    return max(existing) + 1


def save_pose_file(index, pos, rot):

    pose_file = POSE_DIR / f"pose_{index}.txt"

    with open(pose_file, "w") as f:

        f.write(f"X {pos[0]:.6f}\n")
        f.write(f"Y {pos[1]:.6f}\n")
        f.write(f"Z {pos[2]:.6f}\n")

        f.write("\n")

        f.write(f"R {rot[0]:.6f}\n")
        f.write(f"P {rot[1]:.6f}\n")
        f.write(f"YAW {rot[2]:.6f}\n")

    return pose_file


def main():

    rclpy.init()

    robot = RobotStateSubscriber()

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

    counter = get_next_index()

    print()
    print("===== Eye-Hand Dataset Collector =====")
    print("Press S = save image + pose")
    print("Press Q = quit")
    print()

    try:

        while True:

            rclpy.spin_once(
                robot,
                timeout_sec=0.0
            )

            frames = pipeline.wait_for_frames()

            color_frame = frames.get_color_frame()

            if not color_frame:
                continue

            image = np.asanyarray(
                color_frame.get_data()
            )

            display = image.copy()

            cv2.putText(
                display,
                f"Index: {counter}",
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0,255,0),
                2
            )

            cv2.imshow(
                "Eye-Hand Calibration",
                display
            )

            key = cv2.waitKey(1) & 0xFF

            if key == ord("s"):

                if robot.pos is None:

                    print("Robot pose not received yet")
                    continue

                image_file = (
                    IMAGE_DIR /
                    f"image_{counter}.png"
                )

                cv2.imwrite(
                    str(image_file),
                    image
                )

                pose_file = save_pose_file(
                    counter,
                    robot.pos,
                    robot.rot
                )

                print()
                print(f"Saved image_{counter}.png")
                print(f"Saved pose_{counter}.txt")
                print(
                    f"POS = {robot.pos}"
                )
                print(
                    f"ROT = {robot.rot}"
                )

                counter += 1

            elif key == ord("q"):
                break

    finally:

        pipeline.stop()

        robot.destroy_node()

        rclpy.shutdown()

        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
