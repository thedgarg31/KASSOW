import time

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint
from kr_msgs.srv import GetRobotPose


class Test(Node):

    def __init__(self):

        super().__init__("pose_then_joint")

        self.pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

        self.pose_client = self.create_client(
            GetRobotPose,
            "/kr/robot/get_robot_pose"
        )

        print("Waiting for pose service...")
        self.pose_client.wait_for_service()

    def get_pose(self):

        future = self.pose_client.call_async(
            GetRobotPose.Request()
        )

        rclpy.spin_until_future_complete(
            self,
            future
        )

        print(future.result())

    def move(self):

        print("Moving in 3 seconds...")
        time.sleep(3)

        start = time.time()

        while rclpy.ok():

            msg = JogJoint()

            msg.jsvel = [
                10.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0,
                0.0
            ]

            self.pub.publish(msg)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            if time.time() - start > 5:
                break

            time.sleep(0.05)

        stop = JogJoint()

        stop.jsvel = [0.0] * 7

        for _ in range(20):

            self.pub.publish(stop)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            time.sleep(0.05)


rclpy.init()

node = Test()

print("\nGetting pose...\n")

node.get_pose()

print("\nPose received.\n")

node.move()

node.destroy_node()

rclpy.shutdown()
