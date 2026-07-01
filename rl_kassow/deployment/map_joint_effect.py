import time
import math

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint
from kr_msgs.srv import GetRobotPose


class JointMapper(Node):

    def __init__(self):
        super().__init__("joint_mapper")

        self.pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

        self.pose_client = self.create_client(
            GetRobotPose,
            "/kr/robot/get_robot_pose"
        )

        print("Waiting for GetRobotPose service...")

        self.pose_client.wait_for_service()

    def get_pose(self):

        future = self.pose_client.call_async(
            GetRobotPose.Request()
        )

        rclpy.spin_until_future_complete(
            self,
            future
        )

        return future.result()

    def print_pose(self, title):

        pose = self.get_pose()

        xyz = pose.pos / 1000.0
        rpy = np.deg2rad(pose.rot)

        print("\n===================================")
        print(title)
        print("===================================")

        print("XYZ (m)")
        print(np.round(xyz, 3))

        print("\nRPY (rad)")
        print(np.round(rpy, 3))

        print()

    def move_joint(
        self,
        joint,
        velocity,
        duration
    ):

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

            msg.jsvel[joint] = velocity

            self.pub.publish(msg)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            if time.time() - start >= duration:
                break

            time.sleep(0.05)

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

        for _ in range(20):

            self.pub.publish(stop)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            time.sleep(0.05)


import numpy as np


def main():

    rclpy.init()

    node = JointMapper()

    joint = int(input("\nJoint (1-7): ")) - 1

    velocity = float(input("Velocity (deg/s): "))

    duration = float(input("Duration (sec): "))

    node.print_pose("BEFORE")

    print("\nStarting in 3 seconds...")
    time.sleep(3)

    node.move_joint(
        joint,
        velocity,
        duration
    )

    time.sleep(1)

    node.print_pose("AFTER")

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
