from envs.kassow.reach_env import KassowReachEnv

from scipy.spatial.transform import Rotation


env = KassowReachEnv()

obs, info = env.reset()

R = env.data.xmat[7].reshape(3, 3)

rpy = Rotation.from_matrix(
    R
).as_euler(
    "xyz",
    degrees=True
)

print()
print("Rotation Matrix:")
print(R)

print()
print("Roll Pitch Yaw:")
print(rpy)
