from envs.kassow.reach_env import KassowReachEnv
import numpy as np

env = KassowReachEnv()

obs, info = env.reset()

for i in range(10):
    action = np.random.uniform(-1, 1, size=7)

    obs, reward, terminated, truncated, info = env.step(action)

    print(
        i,
        "distance =", round(info["distance"], 4),
        "reward =", round(reward, 4)
    )
