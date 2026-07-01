from stable_baselines3 import SAC

from envs.kassow.reach_env import KassowReachEnv

import mujoco
import mujoco.viewer
import numpy as np
import time


env = KassowReachEnv()

model = SAC.load(
    "models/kassow_sac_phase4.zip"
)

obs, info = env.reset()

print("\n========================")
print("PHASE 4 DEMO")
print("========================")
print("Goal XYZ:", env.goal)
print("Goal RPY:", env.goal_rpy)
print()

with mujoco.viewer.launch_passive(
    env.model,
    env.data
) as viewer:

    viewer.cam.lookat[:] = [0.0, 0.0, 0.7]
    viewer.cam.distance = 2.2
    viewer.cam.azimuth = 90
    viewer.cam.elevation = -20

    last_print = time.time()

    while viewer.is_running():

        action, _ = model.predict(
            obs,
            deterministic=True
        )

        obs, reward, terminated, truncated, info = env.step(
            action
        )

        viewer.user_scn.ngeom = 0

        mujoco.mjv_initGeom(
            viewer.user_scn.geoms[0],
            mujoco.mjtGeom.mjGEOM_SPHERE,
            np.array([0.03, 0.03, 0.03]),
            env.goal,
            np.eye(3).flatten(),
            np.array([1.0, 0.0, 0.0, 1.0]),
        )

        viewer.user_scn.ngeom = 1

        now = time.time()

        if now - last_print > 1.0:

            print(
                f"Distance: {info['distance']:.4f} m | "
                f"Orientation Error: {info['orientation_error']:.4f} rad"
            )

            last_print = now

        viewer.sync()

        time.sleep(0.02)

        if terminated:

            print("\n========================")
            print("TARGET REACHED")
            print("========================")

            print("Distance:", info["distance"])
            print("Orientation Error:",
                  info["orientation_error"])

            print("Waiting 3 seconds...\n")

            time.sleep(3)

            obs, info = env.reset()

            print("New Goal XYZ:", env.goal)
            print("New Goal RPY:", env.goal_rpy)
            print()

        elif truncated:

            print("\nEpisode Timeout\n")

            obs, info = env.reset()

            print("New Goal XYZ:", env.goal)
            print("New Goal RPY:", env.goal_rpy)
            print()
