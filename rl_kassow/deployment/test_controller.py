import rclpy

from robot_controller import RobotController


def main():

    rclpy.init()

    robot = RobotController()

    print("Moving +X for 2 seconds...")
    robot.move_x(100, 2)

    print("Waiting...")
    import time
    time.sleep(2)

    print("Moving -X for 2 seconds...")
    robot.move_x(-100, 2)

    print("Waiting...")
    time.sleep(2)

    robot.stop()

    robot.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
