import rclpy
from rclpy.node import Node
from kr_msgs.msg import SystemState

robot_pose = {
    "pos": [0.0, 0.0, 0.0],
    "rot": [0.0, 0.0, 0.0]
}

class PoseListener(Node):

    def __init__(self):
        super().__init__('pose_listener')

        self.subscription = self.create_subscription(
            SystemState,
            '/kr/system/state',
            self.callback,
            10
        )

    def callback(self, msg):

        robot_pose["pos"] = list(msg.pos)
        robot_pose["rot"] = list(msg.rot)


def start_ros():
    rclpy.init()
    node = PoseListener()
    return node
