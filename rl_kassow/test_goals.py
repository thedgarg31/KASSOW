from stable_baselines3 import SAC
from envs.kassow.reach_env import KassowReachEnv

env = KassowReachEnv()
model = SAC.load("models/kassow_sac_random_goal")

tests = [
    [0.20, 0.00, 1.20],
    [0.25, 0.10, 1.20],
    [0.30, 0.00, 1.30],
    [0.35, 0.10, 1.30],
    [0.30, -0.10, 1.25],
]

for goal in tests:

    env.goal = goal

    obs = env._get_observation()

    done = False

    while not done:

        action, _ = model.predict(
            obs,
            deterministic=True
        )

        obs, reward, terminated, truncated, info = env.step(
            action
        )

        done = terminated or truncated

    print(
        "Goal:",
        goal,
        "| Success:",
        info["success"],
        "| Distance:",
        round(info["distance"], 4)
    )
