from stable_baselines3 import SAC
from envs.kassow.reach_env import KassowReachEnv

env = KassowReachEnv()

model = SAC.load(
    "models/kassow_sac_first",
    env=env,
)

obs, info = env.reset()

for step in range(50):

    action, _ = model.predict(
        obs,
        deterministic=True,
    )

    obs, reward, terminated, truncated, info = env.step(
        action
    )

    print(
        f"step={step:03d}",
        f"distance={info['distance']:.4f}",
        f"reward={reward:.4f}",
    )

    if terminated:
        print("SUCCESS")
        break

    if truncated:
        print("TIMEOUT")
        break
