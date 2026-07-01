import rclpy

from robot_controller import RobotController

rclpy.init()

robot = RobotController()

print("Forward")

robot.move(vx=40, duration=2)

print("Back")

robot.move(vx=-40, duration=2)

robot.destroy_node()

rclpy.shutdown()
