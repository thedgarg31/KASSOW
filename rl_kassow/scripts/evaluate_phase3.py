from stable_baselines3 import SAC

from envs.kassow.reach_env import KassowReachEnv


NUM_EPISODES = 100


env = KassowReachEnv()

model = SAC.load(
    "models/kassow_sac_phase3"
)

successes = 0

all_distances = []

for episode in range(NUM_EPISODES):

    obs, info = env.reset()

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

    final_distance = info["distance"]

    all_distances.append(
        final_distance
    )

    if info["success"]:
        successes += 1

    print(
        f"Episode {episode + 1:03d} | "
        f"Success={info['success']} | "
        f"Distance={final_distance:.4f}"
    )

print()
print("=" * 50)

print(
    "Successes:",
    successes
)

print(
    "Episodes :",
    NUM_EPISODES
)

print(
    "Success Rate:",
    round(
        100 * successes / NUM_EPISODES,
        2
    ),
    "%"
)

print(
    "Average Distance:",
    round(
        sum(all_distances) / len(all_distances),
        4
    )
)

print(
    "Best Distance:",
    round(
        min(all_distances),
        4
    )
)

print(
    "Worst Distance:",
    round(
        max(all_distances),
        4
    )
)

print("=" * 50)
