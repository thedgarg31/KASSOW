from occlusion_env import OcclusionEnv
import random

env = OcclusionEnv()

obs, _ = env.reset()

while True:

    action = random.randint(0, 3)

    obs, reward, done, truncated, _ = env.step(action)

    print(
        "Visible:",
        obs[-1],
        "Reward:",
        reward
    )

    env.render()

    if done or truncated:

        obs, _ = env.reset()