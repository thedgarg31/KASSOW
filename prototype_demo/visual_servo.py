IMAGE_WIDTH = 640
IMAGE_HEIGHT = 480

CENTER_X = IMAGE_WIDTH // 2
CENTER_Y = IMAGE_HEIGHT // 2

# Pixel deadband
PIXEL_THRESHOLD = 15

# Pixel tolerance before allowing full forward motion
CENTER_THRESHOLD = 25

# Desired grasp distance (meters)
TARGET_DISTANCE = 0.23

# Acceptable distance error
DISTANCE_TOLERANCE = 0.02

# Proportional gains
KP_X = 0.18
KP_Y = 0.18

# Velocity limits (mm/s)
MAX_XY_SPEED = 40
MIN_XY_SPEED = 6

# Forward speeds
FORWARD_SPEED = 30
SLOW_FORWARD_SPEED = 10


class VisualServo:

    def compute(self, target):

        if target is None:
            return None

        cx = target["cx"]
        cy = target["cy"]
        z = target["z"]

        error_x = cx - CENTER_X
        error_y = cy - CENTER_Y

        vx = 0.0
        vy = 0.0
        vz = 0.0

        #################################################
        # LEFT / RIGHT
        #################################################

        if abs(error_x) > PIXEL_THRESHOLD:

            speed = abs(error_x) * KP_X
            speed = max(speed, MIN_XY_SPEED)
            speed = min(speed, MAX_XY_SPEED)

            # Flip these two signs if robot moves the wrong way
            if error_x > 0:
                vy = -speed
            else:
                vy = speed

        #################################################
        # UP / DOWN
        #################################################

        if abs(error_y) > PIXEL_THRESHOLD:

            speed = abs(error_y) * KP_Y
            speed = max(speed, MIN_XY_SPEED)
            speed = min(speed, MAX_XY_SPEED)

            if error_y > 0:
                vz = -speed
            else:
                vz = speed

        #################################################
        # CENTER CHECK
        #################################################

        centered = (
            abs(error_x) <= CENTER_THRESHOLD
            and
            abs(error_y) <= CENTER_THRESHOLD
        )

        #################################################
        # FORWARD
        #################################################

        if z > TARGET_DISTANCE + DISTANCE_TOLERANCE:

            if centered:
                vx = FORWARD_SPEED
            else:
                # Continue creeping while centering
                vx = SLOW_FORWARD_SPEED

        #################################################
        # TARGET REACHED
        #################################################

        reached = (
            centered
            and
            z <= TARGET_DISTANCE + DISTANCE_TOLERANCE
        )

        #################################################
        # DEBUG
        #################################################

        print()
        print("----------------------------")
        print(f"CX : {cx}")
        print(f"CY : {cy}")
        print(f"EX : {error_x}")
        print(f"EY : {error_y}")
        print(f"Distance : {z:.3f}")
        print(f"Centered : {centered}")
        print(f"VX : {vx}")
        print(f"VY : {vy}")
        print(f"VZ : {vz}")
        print(f"Reached : {reached}")

        return {

            "vx": vx,
            "vy": vy,
            "vz": vz,

            "distance": z,

            "error_x": error_x,
            "error_y": error_y,

            "reached": reached,

        }
