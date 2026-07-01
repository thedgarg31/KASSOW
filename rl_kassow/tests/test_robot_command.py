import time

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint


class CommandPublisher(Node):

    def __init__(self):

        super().__init__("command_pub")

        self.pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )


rclpy.init()

node = CommandPublisher()

msg = JogJoint()

msg.jsvel = [
    0.1,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
    0.0,
]

for _ in range(50):

    node.pub.publish(msg)

    time.sleep(0.05)

msg.jsvel = [0.0]*7

node.pub.publish(msg)

print("Done")

