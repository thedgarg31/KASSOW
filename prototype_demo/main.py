import rclpy

from robot_controller import RobotController
from vision import Vision
from visual_servo import VisualServo


def main():

    rclpy.init()

    robot = RobotController()

    vision = Vision()

    servo = VisualServo()

    print("\nCENTERING TEST\n")

    try:

        while True:

            alive = vision.update()

            if alive is False:
                break

            target = vision.get_target()

            if target is None:

                robot.stop()

                continue

            motion = servo.compute(target)
            print(f"Forward VX = {motion['vx']}")

            print(
                "\n-------------------------"
            )

            print(
                f"CX : {target['cx']}"
            )

            print(
                f"CY : {target['cy']}"
            )

            print(
                f"EX : {motion['error_x']:.0f}"
            )

            print(
                f"EY : {motion['error_y']:.0f}"
            )

            print(
                f"VX : {motion['vx']}"
            )

            print(
                f"VY : {motion['vy']}"
            )

            print(
                f"VZ : {motion['vz']}"
            )

            robot.move_for(

                vx=motion["vx"],

                vy=motion["vy"],

                vz=motion["vz"],

                duration=0.05,

            )

    finally:

        robot.stop()

        robot.destroy_node()

        vision.stop()

        rclpy.shutdown()


if __name__ == "__main__":

    main()
