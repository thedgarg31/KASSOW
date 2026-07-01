import time
import rclpy

from rclpy.node import Node
from kr_msgs.msg import JogJoint


class JogTester(Node):

    def __init__(self):
        super().__init__("jog_tester")

        self.pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

    def send(self):

        msg = JogJoint()

        msg.jsvel = [
            2.0,   # joint1 deg/sec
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

    node = JogTester()

    start = time.time()

    while time.time() - start < 1.0:

        node.send()
        rclpy.spin_once(
            node,
            timeout_sec=0.01
        )

    stop_msg = JogJoint()
    stop_msg.jsvel = [0.0] * 7

    for _ in range(20):
        node.pub.publish(stop_msg)

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
