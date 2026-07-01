import rclpy
from rclpy.node import Node

from kr_msgs.msg import SystemState


class StateReader(Node):

    def __init__(self):
        super().__init__("state_reader")

        self.subscription = self.create_subscription(
            SystemState,
            "/kr/system/state",
            self.callback,
            10
        )

    def callback(self, msg):

        print("\nTCP Position:")
        print(msg.pos)

        print("Joints:")
        print(msg.sensed_pos)


rclpy.init()

node = StateReader()

rclpy.spin(node)
