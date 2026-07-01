import pygame
import sys

# =========================
# SETTINGS
# =========================

WIDTH = 640
HEIGHT = 480

CAMERA_STEP = 10
OBJECT_STEP = 10
OCCLUDER_STEP = 10

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Manual Occlusion Simulator")

font = pygame.font.SysFont(None, 28)

clock = pygame.time.Clock()

# =========================
# INITIAL POSITIONS
# =========================

camera_x = 320
camera_y = 240

object_x = 450
object_y = 240

occluder_x = 400
occluder_y = 240

occluder_w = 80
occluder_h = 120

running = True

# =========================
# MAIN LOOP
# =========================

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # -------------------------
    # CAMERA (WASD)
    # -------------------------

    if keys[pygame.K_a]:
        camera_x -= CAMERA_STEP

    if keys[pygame.K_d]:
        camera_x += CAMERA_STEP

    if keys[pygame.K_w]:
        camera_y -= CAMERA_STEP

    if keys[pygame.K_s]:
        camera_y += CAMERA_STEP

    # -------------------------
    # OBJECT (IJKL)
    # -------------------------

    if keys[pygame.K_j]:
        object_x -= OBJECT_STEP

    if keys[pygame.K_l]:
        object_x += OBJECT_STEP

    if keys[pygame.K_i]:
        object_y -= OBJECT_STEP

    if keys[pygame.K_k]:
        object_y += OBJECT_STEP

    # -------------------------
    # OCCLUDER (ARROWS)
    # -------------------------

    if keys[pygame.K_LEFT]:
        occluder_x -= OCCLUDER_STEP

    if keys[pygame.K_RIGHT]:
        occluder_x += OCCLUDER_STEP

    if keys[pygame.K_UP]:
        occluder_y -= OCCLUDER_STEP

    if keys[pygame.K_DOWN]:
        occluder_y += OCCLUDER_STEP

    # =========================
    # VISIBILITY CHECK
    # =========================

    visible = 1

    if (
        object_x > occluder_x
        and object_x < occluder_x + occluder_w
        and object_y > occluder_y
        and object_y < occluder_y + occluder_h
    ):
        visible = 0

    # =========================
    # DRAW
    # =========================

    screen.fill((255, 255, 255))

    # Occluder (red)
    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (occluder_x, occluder_y, occluder_w, occluder_h),
    )

    # Object (green)
    pygame.draw.circle(
        screen,
        (0, 255, 0),
        (object_x, object_y),
        12,
    )

    # Camera (blue)
    pygame.draw.circle(
        screen,
        (0, 0, 255),
        (camera_x, camera_y),
        10,
    )

    # Status text

    text1 = font.render(
        f"Camera: ({camera_x}, {camera_y})",
        True,
        (0, 0, 0),
    )

    text2 = font.render(
        f"Object: ({object_x}, {object_y})",
        True,
        (0, 0, 0),
    )

    text3 = font.render(
        f"Occluder: ({occluder_x}, {occluder_y})",
        True,
        (0, 0, 0),
    )

    text4 = font.render(
        f"Visible: {visible}",
        True,
        (0, 150, 0) if visible else (255, 0, 0),
    )

    screen.blit(text1, (10, 10))
    screen.blit(text2, (10, 40))
    screen.blit(text3, (10, 70))
    screen.blit(text4, (10, 100))

    pygame.display.flip()

    clock.tick(60)

pygame.quit()
sys.exit()