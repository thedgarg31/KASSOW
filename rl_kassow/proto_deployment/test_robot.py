import rclpy

from robot import Robot


rclpy.init()

robot = Robot()

robot.print_pose()

print("\nTesting MoveJoint Service...")

result = robot.move_joint_config(
    [
        -8.10,
        41.50,
        5.13,
        56.42,
        -5.83,
        82.97,
        -27.61
    ],
    seconds=5
)

print(result)

robot.destroy_node()

rclpy.shutdown()
