import time

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogLinear


class JogLinearController(Node):

    def __init__(self):

        super().__init__("linear_controller")

        self.publisher = self.create_publisher(
            JogLinear,
            "/kr/motion/jog_linear",
            10
        )

    def publish_velocity(self, vx, vy, vz, rx=0.0, ry=0.0, rz=0.0):

        msg = JogLinear()

        msg.vel = [
            float(vx),
            float(vy),
            float(vz)
        ]

        msg.rot = [
            float(rx),
            float(ry),
            float(rz)
        ]

        self.publisher.publish(msg)

    def stop(self):

        self.publish_velocity(
            0,
            0,
            0,
            0,
            0,
            0
        )

    def jog(self, vx, vy, vz, duration):

        end_time = time.time() + duration

        while time.time() < end_time:

            self.publish_velocity(vx, vy, vz)

            rclpy.spin_once(
                self,
                timeout_sec=0
            )

            time.sleep(0.01)

        self.stop()
    def move_x(self, speed, duration):
        self.jog(speed, 0, 0, duration)

    def move_y(self, speed, duration):
        self.jog(0, speed, 0, duration)

    def move_z(self, speed, duration):
        self.jog(0, 0, speed, duration)

    def move_left(self, speed=50, duration=0.2):
        self.move_x(-speed, duration)

    def move_right(self, speed=50, duration=0.2):
        self.move_x(speed, duration)

    def move_forward(self, speed=50, duration=0.2):
        self.move_y(speed, duration)

    def move_backward(self, speed=50, duration=0.2):
        self.move_y(-speed, duration)

    def move_up(self, speed=50, duration=0.2):
        self.move_z(speed, duration)

    def move_down(self, speed=50, duration=0.2):
        self.move_z(-speed, duration)

def main():

    rclpy.init()

    robot = JogLinearController()
    print("=======================")
    print("Testing +Z")
    print("=======================")

    time.sleep(3)

    robot.move_z(
    speed=-50,
    duration=2
    )

    robot.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":
    main()
