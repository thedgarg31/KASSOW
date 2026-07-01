from stable_baselines3 import PPO
from occlusion_env import OcclusionEnv

env = OcclusionEnv()

model = PPO.load("ppo_occlusion")

obs, _ = env.reset()

while True:

    action, _ = model.predict(
        obs,
        deterministic=True
    )

    obs, reward, done, truncated, _ = env.step(action)

    env.render()

    print(
        "Action:",
        action,
        "Visible:",
        obs[2],
        "Reward:",
        reward
    )

    if done or truncated:
        obs, _ = env.reset()