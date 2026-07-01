import time

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint


class JointTester(Node):

    def __init__(self):
        super().__init__("joint_test")

        self.pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

    def send(self, j1):

        msg = JogJoint()

        msg.jsvel = [
            float(j1),
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
        ]

        self.pub.publish(msg)


def main():

    rclpy.init()

    node = JointTester()

    print("\nStarting in 3 seconds...")
    time.sleep(3)

    print("Moving Joint 1 at 2 deg/s")

    start = time.time()

    while rclpy.ok():

        node.send(2.0)

        rclpy.spin_once(
            node,
            timeout_sec=0.0
        )

        if time.time() - start > 2.0:
            break

        time.sleep(0.05)

    print("Stopping robot...")

    for _ in range(20):

        node.send(0.0)

        rclpy.spin_once(
            node,
            timeout_sec=0.0
        )

        time.sleep(0.05)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
