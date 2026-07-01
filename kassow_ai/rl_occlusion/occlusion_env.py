import gymnasium as gym
from gymnasium import spaces
import numpy as np
import cv2


class OcclusionEnv(gym.Env):

    def __init__(self):

        super().__init__()

        self.width = 640
        self.height = 480

        # Actions:
        # 0 = left
        # 1 = right
        # 2 = up
        # 3 = down
        self.action_space = spaces.Discrete(4)

        # Observation:
        # camera_x
        # camera_y
        # object_x
        # object_y
        # occluder_x
        # occluder_y
        # visible_pixels

        self.observation_space = spaces.Box(
            low=0,
            high=max(self.width, self.height),
            shape=(7,),
            dtype=np.float32
        )

        self.reset()

    def reset(self, seed=None, options=None):

        super().reset(seed=seed)

        self.camera_x = 320
        self.camera_y = 240

        # Random object position
        self.object_x = np.random.randint(100, 540)
        self.object_y = np.random.randint(100, 380)

        # More random occluder position
        self.occluder_x = np.random.randint(150, 500)
        self.occluder_y = np.random.randint(150, 350)

        self.steps = 0

        return self._get_obs(), {}

    def _is_visible(self):

        object_dist = np.sqrt(
            (self.camera_x - self.object_x) ** 2 +
            (self.camera_y - self.object_y) ** 2
        )

        occluder_dist = np.sqrt(
            (self.camera_x - self.occluder_x) ** 2 +
            (self.camera_y - self.occluder_y) ** 2
        )

        if occluder_dist < object_dist:
            return 0

        return 1

    def _get_obs(self):

        visible_pixels = self._is_visible()

        return np.array([
            self.camera_x,
            self.camera_y,
            self.object_x,
            self.object_y,
            self.occluder_x,
            self.occluder_y,
            visible_pixels
        ], dtype=np.float32)

    def step(self, action):

        if action == 0:
            self.camera_x -= 10

        elif action == 1:
            self.camera_x += 10

        elif action == 2:
            self.camera_y -= 10

        elif action == 3:
            self.camera_y += 10

        self.camera_x = np.clip(
            self.camera_x,
            0,
            self.width
        )

        self.camera_y = np.clip(
            self.camera_y,
            0,
            self.height
        )

        self.steps += 1

        visible_pixels = self._is_visible()

        # --------------------
        # Reward Shaping
        # --------------------

        reward = -0.1

        # Small reward for improving visibility
        reward += visible_pixels * 0.05

        # Big reward when object becomes visible
        if visible_pixels > 0:
            reward += 100

        terminated = visible_pixels > 0

        truncated = self.steps >= 100

        # Debug Output
        print(
            "Camera X:", self.camera_x,
            "Camera Y:", self.camera_y,
            "Visible:", visible_pixels
        )

        return (
            self._get_obs(),
            reward,
            terminated,
            truncated,
            {}
        )

    def render(self):

        img = np.ones(
            (self.height, self.width, 3),
            dtype=np.uint8
        ) * 255

        # Occluder
        cv2.rectangle(
            img,
            (
                self.occluder_x - 50,
                self.occluder_y - 50
            ),
            (
                self.occluder_x + 50,
                self.occluder_y + 50
            ),
            (0, 0, 0),
            -1
        )

        # Object
        cv2.circle(
            img,
            (
                self.object_x,
                self.object_y
            ),
            20,
            (0, 255, 0),
            -1
        )

        # Camera
        cv2.circle(
            img,
            (
                self.camera_x,
                self.camera_y
            ),
            10,
            (0, 0, 255),
            -1
        )

        cv2.imshow(
            "RL Occlusion",
            img
        )

        cv2.waitKey(50)