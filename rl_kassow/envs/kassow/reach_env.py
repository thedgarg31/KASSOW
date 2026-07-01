from gymnasium import spaces
import numpy as np
import gymnasium as gym
import mujoco

from scipy.spatial.transform import Rotation


class KassowReachEnv(gym.Env):
    """
    Phase 4
    Full 6D Pose Reaching
    XYZ + Orientation
    """

    def __init__(self, use_file_goal=False):
        super().__init__()

        self.use_file_goal = use_file_goal

        self.urdf_path = (
            "/home/uzi/rl_kassow/robot/urdf/kr1018_mujoco.urdf"
        )

        self.model = mujoco.MjModel.from_xml_path(
            self.urdf_path
        )

        self.data = mujoco.MjData(
            self.model
        )

        self.action_scale = 0.03

        self.success_threshold = 0.03
        self.orientation_threshold = 0.20

        self.max_episode_steps = 200
        self.current_step = 0

        self.joint_lower_limits = np.array([
            -2.96705972839,
            -2.09439510239,
            -2.96705972839,
            -2.09439510239,
            -2.96705972839,
            -2.09439510239,
            -3.05432619099,
        ], dtype=np.float32)

        self.joint_upper_limits = np.array([
             2.96705972839,
             2.09439510239,
             2.96705972839,
             2.09439510239,
             2.96705972839,
             2.09439510239,
             3.05432619099,
        ], dtype=np.float32)

        self.observation_space = spaces.Box(
            low=-np.inf,
            high=np.inf,
            shape=(32,),
            dtype=np.float32,
        )

        self.action_space = spaces.Box(
            low=-1.0,
            high=1.0,
            shape=(7,),
            dtype=np.float32,
        )

        self.goal = np.array(
            [0.25, 0.0, 1.20],
            dtype=np.float32,
        )

        self.goal_rpy = np.array(
            [0.0, 0.0, 0.0],
            dtype=np.float32,
        )

        print("Model loaded")
        print("Joints:", self.model.njnt)

    def _get_observation(self):

        mujoco.mj_forward(
            self.model,
            self.data
        )

        qpos = self.data.qpos.copy()
        qvel = self.data.qvel.copy()

        ee_xyz = self.data.xpos[7].copy()

        goal_delta = self.goal - ee_xyz

        rot_matrix = self.data.xmat[7].reshape(3, 3)

        ee_rpy = Rotation.from_matrix(
            rot_matrix
        ).as_euler(
            "xyz",
            degrees=False
        )

        orientation_error = (
            self.goal_rpy - ee_rpy
        )

        obs = np.concatenate(
            [
                qpos,
                qvel,
                ee_xyz,
                self.goal,
                goal_delta,
                ee_rpy,
                self.goal_rpy,
                orientation_error,
            ]
        ).astype(np.float32)

        return obs

    def reset(
        self,
        seed=None,
        options=None
    ):

        super().reset(seed=seed)

        self.current_step = 0

        self.data.qpos[:] = 0.0
        self.data.qvel[:] = 0.0

        if self.use_file_goal:

            try:

                with open(
                    "/home/uzi/rl_kassow/object_goal.txt",
                    "r"
                ) as f:

                    values = list(
                        map(
                            float,
                            f.read().strip().split()
                        )
                    )

                if len(values) >= 6:

                    x, y, z, rx, ry, rz = values[:6]

                    self.goal = np.array(
                        [x, y, z],
                        dtype=np.float32,
                    )

                    self.goal_rpy = np.array(
                        [rx, ry, rz],
                        dtype=np.float32,
                    )

                else:

                    x, y, z = values[:3]

                    self.goal = np.array(
                        [x, y, z],
                        dtype=np.float32,
                    )

                    self.goal_rpy = np.array(
                        [0.0, 0.0, 0.0],
                        dtype=np.float32,
                    )

            except Exception:

                self.goal = np.array(
                    [0.25, 0.0, 1.20],
                    dtype=np.float32,
                )

                self.goal_rpy = np.array(
                    [0.0, 0.0, 0.0],
                    dtype=np.float32,
                )

        else:

            self.goal = np.array(
                [
                    np.random.uniform(0.15, 0.35),
                    np.random.uniform(-0.20, 0.20),
                    np.random.uniform(1.10, 1.40),
                ],
                dtype=np.float32,
            )

            self.goal_rpy = np.array(
                [
                    np.random.uniform(-0.5, 0.5),
                    np.random.uniform(-0.5, 0.5),
                    np.random.uniform(-0.5, 0.5),
                ],
                dtype=np.float32,
            )

        mujoco.mj_forward(
            self.model,
            self.data
        )

        return self._get_observation(), {}

    def step(self, action):

        self.current_step += 1

        action = np.asarray(
            action,
            dtype=np.float32
        )

        action = np.clip(
            action,
            -1.0,
            1.0
        )

        delta_q = (
            action *
            self.action_scale
        )

        new_qpos = (
            self.data.qpos +
            delta_q
        )

        new_qpos = np.clip(
            new_qpos,
            self.joint_lower_limits,
            self.joint_upper_limits
        )

        self.data.qpos[:] = new_qpos

        mujoco.mj_forward(
            self.model,
            self.data
        )

        ee_xyz = self.data.xpos[7].copy()

        distance = np.linalg.norm(
            ee_xyz - self.goal
        )

        rot_matrix = self.data.xmat[7].reshape(3, 3)

        ee_rpy = Rotation.from_matrix(
            rot_matrix
        ).as_euler(
            "xyz",
            degrees=False
        )

        orientation_error = np.linalg.norm(
            self.goal_rpy - ee_rpy
        )

        reward = (
            -distance
            -0.3 * orientation_error
        )

        success = (
            distance < self.success_threshold
            and
            orientation_error < self.orientation_threshold
        )

        if success:
            reward += 10.0

        terminated = success

        truncated = (
            self.current_step >=
            self.max_episode_steps
        )

        info = {
            "distance": float(distance),
            "orientation_error": float(orientation_error),
            "success": bool(success),
            "step": self.current_step,
        }

        return (
            self._get_observation(),
            reward,
            terminated,
            truncated,
            info,
        )
