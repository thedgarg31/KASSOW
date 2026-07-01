from envs.kassow.reach_env import KassowReachEnv

import numpy as np


env = KassowReachEnv()

obs, info = env.reset()

print()

print("End Effector Position:")
print(
    env.data.xpos[7]
)

print()

print("Rotation Matrix:")
print(
    env.data.xmat[7].reshape(3, 3)
)

print()

print("Shape:")
print(
    env.data.xmat[7].shape
)
