from stable_baselines3 import SAC

from envs.kassow.real_robot_env import KassowRealEnv

env = KassowRealEnv()

model = SAC(
    "MlpPolicy",
    env,
    verbose=1,
)

model.learn(
    total_timesteps=1000
)
