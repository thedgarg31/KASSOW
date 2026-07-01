from envs.kassow.reach_env import KassowReachEnv

from scipy.spatial.transform import Rotation
import numpy as np


env = KassowReachEnv()

obs, info = env.reset()

print("\nINITIAL")

R = env.data.xmat[7].reshape(3, 3)

rpy = Rotation.from_matrix(
    R
).as_euler(
    "xyz",
    degrees=True
)

print("RPY:", rpy)

action = np.array(
    [1, 1, 1, 1, 1, 1, 1],
    dtype=np.float32
)

for i in range(50):

    obs, reward, terminated, truncated, info = env.step(
        action
    )

print("\nAFTER MOTION")

R = env.data.xmat[7].reshape(3, 3)

rpy = Rotation.from_matrix(
    R
).as_euler(
    "xyz",
    degrees=True
)

print("RPY:", rpy)
