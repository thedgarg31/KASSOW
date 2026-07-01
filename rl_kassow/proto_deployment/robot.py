import time
import numpy as np

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint
from kr_msgs.srv import GetRobotPose
from kr_msgs.srv import MoveJoint


class Robot(Node):

    def __init__(self):

        super().__init__("proto_robot")

        self.jog_pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

        self.pose_client = self.create_client(
            GetRobotPose,
            "/kr/robot/get_robot_pose"
        )

        self.move_client = self.create_client(
            MoveJoint,
            "/kr/motion/move_joint"
        )

        print("Waiting for ROS services...")

        self.pose_client.wait_for_service()
        self.move_client.wait_for_service()

        print("Robot ready.")

    def get_pose(self):

        future = self.pose_client.call_async(
            GetRobotPose.Request()
        )

        rclpy.spin_until_future_complete(
            self,
            future
        )

        return future.result()

    def print_pose(self):

        pose = self.get_pose()

        xyz = pose.pos / 1000.0

        print("\nCurrent TCP")

        print(
            np.round(
                xyz,
                3
            )
        )

        print("\nJoint Angles")

        print(
            np.round(
                pose.jsconf,
                2
            )
        )

    def move_joint_config(
        self,
        joints,
        seconds=5.0
    ):

        req = MoveJoint.Request()

        req.jsconf = list(joints)

        req.ttype = 1
        req.tvalue = float(seconds)

        req.bpoint = 0
        req.btype = 1
        req.bvalue = 2.0

        req.sync = 0.0
        req.chaining = 1

        future = self.move_client.call_async(req)

        rclpy.spin_until_future_complete(
            self,
            future
        )

        return future.result()

    def jog_joint(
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

            self.jog_pub.publish(msg)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            if time.time() - start >= duration:
                break

            time.sleep(0.05)

        self.stop()

    def stop(self):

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

        for _ in range(20):

            self.jog_pub.publish(msg)

            rclpy.spin_once(
                self,
                timeout_sec=0.0
            )

            time.sleep(0.05)
