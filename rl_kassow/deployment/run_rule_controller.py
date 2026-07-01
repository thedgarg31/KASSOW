import time
import numpy as np

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogJoint
from kr_msgs.srv import GetRobotPose


GOAL_FILE = "/home/uzi/rl_kassow/object_goal.txt"


class RuleController(Node):

    def __init__(self):

        super().__init__("rule_controller")

        self.pose_client = self.create_client(
            GetRobotPose,
            "/kr/robot/get_robot_pose"
        )

        while not self.pose_client.wait_for_service(timeout_sec=1.0):
            print("Waiting for GetRobotPose service...")

        self.jog_pub = self.create_publisher(
            JogJoint,
            "/kr/motion/jog_joint",
            10
        )

    def get_robot_pose(self):

        future = self.pose_client.call_async(
            GetRobotPose.Request()
        )

        rclpy.spin_until_future_complete(
            self,
            future
        )

        result = future.result()

        xyz = result.pos / 1000.0
        rpy = np.deg2rad(result.rot)

        return xyz, rpy

    def read_goal(self):

        with open(GOAL_FILE, "r") as f:

            values = list(
                map(
                    float,
                    f.read().split()
                )
            )

        goal_xyz = np.array(values[:3])

        goal_rpy = np.array(values[3:])

        return goal_xyz, goal_rpy

    def stop_robot(self):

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

        self.jog_pub.publish(msg)


def main():

    rclpy.init()

    node = RuleController()

    print("\n======================================")
    print("RULE BASED CONTROLLER")
    print("======================================")

    try:

        while rclpy.ok():

            goal_xyz, goal_rpy = node.read_goal()

            robot_xyz, robot_rpy = node.get_robot_pose()

            error_xyz = goal_xyz - robot_xyz

            error_rpy = goal_rpy - robot_rpy

            print("\n--------------------------------")

            print("Bottle XYZ")
            print(np.round(goal_xyz, 3))

            print()

            print("Robot XYZ")
            print(np.round(robot_xyz, 3))

            print()

            print("XYZ Error")
            print(np.round(error_xyz, 3))

            print()

            print("Bottle RPY")
            print(np.round(goal_rpy, 3))

            print()

            print("Robot RPY")
            print(np.round(robot_rpy, 3))

            print()

            print("RPY Error")
            print(np.round(error_rpy, 3))

            node.stop_robot()

            time.sleep(0.5)

    except KeyboardInterrupt:

        node.stop_robot()

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
