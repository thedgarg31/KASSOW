import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogLinear
from kr_msgs.srv import GetRobotPose


class KassowBridge(Node):

    def __init__(self):

        super().__init__('kassow_bridge')

        self.pose_client = self.create_client(
            GetRobotPose,
            '/kr/robot/get_robot_pose'
        )

        self.jog_pub = self.create_publisher(
            JogLinear,
            '/kr/motion/jog_linear',
            10
        )

        while not self.pose_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for pose service...")

    def get_pose(self):

        req = GetRobotPose.Request()

        future = self.pose_client.call_async(req)

        rclpy.spin_until_future_complete(self, future)

        if future.result() is None:
            return None

        return future.result()

    def send_velocity(self, vx, vy, vz):

        msg = JogLinear()

        msg.vel = [
            float(vx),
            float(vy),
            float(vz)
        ]

        msg.rot = [
            0.0,
            0.0,
            0.0
        ]

        self.jog_pub.publish(msg)


def main():

    rclpy.init()

    bridge = KassowBridge()

    while rclpy.ok():

        pose = bridge.get_pose()

        if pose:

            x, y, z = pose.pos

            print(
                f"Robot Position:"
                f" X={x:.1f}"
                f" Y={y:.1f}"
                f" Z={z:.1f}"
            )

        bridge.send_velocity(
            20.0,
            0.0,
            0.0
        )

        rclpy.spin_once(
            bridge,
            timeout_sec=0.1
        )

    bridge.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
