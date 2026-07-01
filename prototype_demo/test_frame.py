import rclpy

from robot_controller import RobotController

rclpy.init()

robot = RobotController()

print("Moving +X for 2 seconds")

robot.move(
    vx=40,
    duration=2,
)

robot.destroy_node()

rclpy.shutdown()
