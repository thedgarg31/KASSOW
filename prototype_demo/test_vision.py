import rclpy

from vision import Vision

rclpy.init()

vision = Vision()

while rclpy.ok():

    rclpy.spin_once(
        vision,
        timeout_sec=0.1,
    )

    if vision.has_target():

        print(
            vision.get_target()
        )
