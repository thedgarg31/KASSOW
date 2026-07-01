from stable_baselines3 import PPO
from occlusion_env import OcclusionEnv

env = OcclusionEnv()

model = PPO(
    "MlpPolicy",
    env,
    verbose=1
)

model.learn(
    total_timesteps=10000
)

model.save("ppo_occlusion")

print("Training Complete!")