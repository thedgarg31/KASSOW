import time

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint


class JointTester(Node):

    def __init__(self):
        super().__init__("joint_tester")

        self.pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

    def move_joint(
        self,
        joint_index,
        velocity,
        duration
    ):

        print("\nMoving...")
        print(f"Joint : {joint_index + 1}")
        print(f"Velocity : {velocity} deg/s")
        print(f"Duration : {duration} sec")

        start = time.time()

        while rclpy.ok():

            msg = JogJoint()

            msg.jsvel = [
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
            ]

            msg.jsvel[joint_index] = velocity

            self.pub.publish(msg)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            if time.time() - start >= duration:
                break

            time.sleep(0.05)

        print("Stopping...")

        for _ in range(20):

            stop = JogJoint()

            stop.jsvel = [
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
            ]

            self.pub.publish(stop)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            time.sleep(0.05)


def main():

    rclpy.init()

    node = JointTester()

    print("\n==============================")
    print("KASSOW JOINT TESTER")
    print("==============================")

    joint = int(
        input(
            "\nJoint Number (1-7): "
        )
    )

    velocity = float(
        input(
            "Velocity (deg/s): "
        )
    )

    duration = float(
        input(
            "Duration (sec): "
        )
    )

    print("\nStarting in 3 seconds...")

    time.sleep(3)

    node.move_joint(
        joint - 1,
        velocity,
        duration
    )

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
