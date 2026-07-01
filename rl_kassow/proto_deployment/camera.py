import rclpy

from rclpy.node import Node

from geometry_msgs.msg import PointStamped

import numpy as np


class Camera(Node):

    def __init__(self):

        super().__init__("camera_module")

        self.latest_xyz = None

        self.subscription = self.create_subscription(

            PointStamped,

            "/bottle_position",

            self.callback,

            10

        )

        print("Waiting for bottle detections...")

    def callback(self, msg):

        self.latest_xyz = np.array(

            [

                msg.point.x,

                msg.point.y,

                msg.point.z

            ],

            dtype=float

        )

    def get_bottle(self):

        while rclpy.ok():

            rclpy.spin_once(

                self,

                timeout_sec=0.1

            )

            if self.latest_xyz is not None:

                return self.latest_xyz.copy()
