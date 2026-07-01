import rclpy

from camera import Camera


def main():

    rclpy.init()

    camera = Camera()

    xyz = camera.get_bottle()

    print()

    print("Bottle Found")

    print(xyz)

    camera.destroy_node()

    rclpy.shutdown()


if __name__ == "__main__":

    main()
