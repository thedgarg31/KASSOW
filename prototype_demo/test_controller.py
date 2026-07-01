import rclpy

from robot_controller import RobotController

rclpy.init()

robot = RobotController()

print("Forward")

robot.move_for(
    vx=40,
    duration=2,
)

robot.stop()

robot.destroy_node()

rclpy.shutdown()
