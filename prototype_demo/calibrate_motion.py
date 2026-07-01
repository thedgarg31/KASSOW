import rclpy
from robot_controller import RobotController

rclpy.init()

robot = RobotController()

tests = [
    ("+X", dict(vx=40)),
    ("-X", dict(vx=-40)),
    ("+Y", dict(vy=40)),
    ("-Y", dict(vy=-40)),
    ("+Z", dict(vz=40)),
    ("-Z", dict(vz=-40)),
]

for name, cmd in tests:

    input(f"\nPress ENTER for {name}")

    robot.move(
        duration=1.5,
        **cmd
    )

robot.destroy_node()

rclpy.shutdown()
