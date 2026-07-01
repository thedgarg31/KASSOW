from envs.kassow.reach_env import KassowReachEnv
import mujoco.viewer
import time

env = KassowReachEnv()

env.reset()

with mujoco.viewer.launch_passive(
    env.model,
    env.data
) as viewer:

    while viewer.is_running():

        viewer.sync()

        time.sleep(0.01)
