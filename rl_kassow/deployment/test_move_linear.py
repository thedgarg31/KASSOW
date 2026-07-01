import rclpy
from rclpy.node import Node

from kr_msgs.srv import MoveLinear
from kr_msgs.srv import GetRobotPose


class MoveLinearTester(Node):

    def __init__(self):

        super().__init__("move_linear_test")

        self.pose_client = self.create_client(
            GetRobotPose,
            "/kr/robot/get_robot_pose"
        )

        self.move_client = self.create_client(
            MoveLinear,
            "/kr/motion/move_linear"
        )

        print("Waiting for services...")

        self.pose_client.wait_for_service()
        self.move_client.wait_for_service()

        print("Services ready.")

    def get_pose(self):

        future = self.pose_client.call_async(
            GetRobotPose.Request()
        )

        rclpy.spin_until_future_complete(
            self,
            future
        )

        return future.result()

    def move_relative(self, dx, dy, dz):

        pose = self.get_pose()

        x = float(pose.pos[0])
        y = float(pose.pos[1])
        z = float(pose.pos[2])

        print("\nCurrent Position")
        print(f"X = {x:.1f}")
        print(f"Y = {y:.1f}")
        print(f"Z = {z:.1f}")

        req = MoveLinear.Request()

        req.pos = [
            x + dx,
            y + dy,
            z + dz
        ]

        req.rot = [
            float(pose.rot[0]),
            float(pose.rot[1]),
            float(pose.rot[2])
        ]

        req.ref = MoveLinear.Request.BASE

        req.ttype = MoveLinear.Request.TT_TIME

        req.tvalue = 4.0

        req.bpoint = MoveLinear.Request.BP_STOP

        req.btype = MoveLinear.Request.BT_TIME

        req.bvalue = 0.0

        req.sync = 0.0

        req.chaining = MoveLinear.Request.CH_INT

        print("\nTarget Position")
        print(req.pos)

        future = self.move_client.call_async(req)

        rclpy.spin_until_future_complete(
            self,
            future
        )

        print("\nResult")

        print(future.result())


def main():

    rclpy.init()

    node = MoveLinearTester()

    print("\nMoving +50 mm in X in 3 seconds...")

    import time
    time.sleep(3)

    node.move_relative(
        50,
        0,
        0
    )

    node.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
