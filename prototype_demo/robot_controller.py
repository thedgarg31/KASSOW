import time

import rclpy
from rclpy.node import Node

from kr_msgs.msg import JogLinear


class RobotController(Node):

    def __init__(self):

        super().__init__("robot_controller")

        self.publisher = self.create_publisher(
            JogLinear,
            "/kr/motion/jog_linear",
            10,
        )

        print("Robot Controller Ready")

    ##############################################################
    # Send one velocity command
    ##############################################################

    def send_velocity(
        self,
        vx=0,
        vy=0,
        vz=0,
        rx=0,
        ry=0,
        rz=0,
    ):

        msg = JogLinear()

        msg.vel = [
            float(vx),
            float(vy),
            float(vz),
        ]

        msg.rot = [
            float(rx),
            float(ry),
            float(rz),
        ]

        self.publisher.publish(msg)

    ##############################################################
    # Keep sending a velocity for some duration
    ##############################################################

    def move_for(
        self,
        vx=0,
        vy=0,
        vz=0,
        rx=0,
        ry=0,
        rz=0,
        duration=0.1,
        rate=100,
    ):

        start = time.time()

        dt = 1.0 / rate

        while time.time() - start < duration:

            self.send_velocity(
                vx,
                vy,
                vz,
                rx,
                ry,
                rz,
            )

            time.sleep(dt)

    ##############################################################
    # Stop robot
    ##############################################################

    def stop(self):

        for _ in range(20):

            self.send_velocity(
                0,
                0,
                0,
                0,
                0,
                0,
            )

            time.sleep(0.01)
