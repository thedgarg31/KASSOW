import time
import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogLinear


class RobotController(Node):

    def __init__(self):

        super().__init__("robot_controller")

        self.pub = self.create_publisher(
            JogLinear,
            "/kr/motion/jog_linear",
            10
        )

    def send_velocity(self, vx, vy, vz,
                      rx=0.0, ry=0.0, rz=0.0):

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

        self.pub.publish(msg)
    def move_x(self, speed, duration):
        self.move_for_time(speed, 0, 0, duration=duration)

    def move_y(self, speed, duration):
        self.move_for_time(0, speed, 0, duration=duration)

    def move_z(self, speed, duration):
        self.move_for_time(0, 0, speed, duration=duration)

    def move_xyz(self, vx, vy, vz, duration):
        self.move_for_time(vx, vy, vz, duration=duration)   
    def move_for_time(self,
                      vx,
                      vy,
                      vz,
                      rx=0,
                      ry=0,
                      rz=0,
                      duration=1.0):

        start = time.time()

        while time.time() - start < duration:

            self.send_velocity(
                vx,
                vy,
                vz,
                rx,
                ry,
                rz
            )

            time.sleep(0.01)

        self.stop()

    def rotate_roll(self, speed, duration):
        self.move_for_time(0, 0, 0, speed, 0, 0, duration)

    def rotate_pitch(self, speed, duration):
        self.move_for_time(0, 0, 0, 0, speed, 0, duration)

    def rotate_yaw(self, speed, duration):
        self.move_for_time(0, 0, 0, 0, 0, speed, duration)

    def stop(self):

        self.send_velocity(
            0,
            0,
            0,
            0,
            0,
            0
        )
