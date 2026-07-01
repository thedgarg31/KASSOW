import time
import numpy as np
import rclpy

from kr_msgs.srv import GetRobotPose


def read_goal():
    try:
        with open("/home/uzi/rl_kassow/object_goal.txt") as f:
            values = list(map(float, f.read().split()))

        if len(values) == 6:
            return values

    except Exception:
        pass

    return [0.25, 0.0, 1.2, 0.0, 0.0, 0.0]


def main():

    rclpy.init()

    node = rclpy.create_node("robot_state_inspector")

    client = node.create_client(
        GetRobotPose,
        "/kr/robot/get_robot_pose"
    )

    print("Waiting for GetRobotPose service...")

    client.wait_for_service()

    while rclpy.ok():

        future = client.call_async(
            GetRobotPose.Request()
        )

        rclpy.spin_until_future_complete(
            node,
            future
        )

        result = future.result()

        if result is None:
            continue

        goal = read_goal()

        q_deg = np.array(result.jsconf)

        q_rad = np.deg2rad(q_deg)

        ee_xyz = np.array(result.pos) / 1000.0

        ee_rpy = np.deg2rad(
            np.array(result.rot)
        )

        goal_xyz = np.array(goal[:3])

        goal_rpy = np.array(goal[3:])

        goal_delta = goal_xyz - ee_xyz

        orientation_error = (
            goal_rpy - ee_rpy
        )

        print("\n" + "=" * 60)

        print("\nJoint Angles (deg)")
        print(np.round(q_deg, 2))

        print("\nJoint Angles (rad)")
        print(np.round(q_rad, 3))

        print("\nCurrent TCP XYZ (m)")
        print(np.round(ee_xyz, 3))

        print("\nGoal XYZ (m)")
        print(np.round(goal_xyz, 3))

        print("\nGoal Delta")
        print(np.round(goal_delta, 3))

        print("\nCurrent RPY (rad)")
        print(np.round(ee_rpy, 3))

        print("\nGoal RPY (rad)")
        print(np.round(goal_rpy, 3))

        print("\nOrientation Error")
        print(np.round(orientation_error, 3))

        time.sleep(1)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
