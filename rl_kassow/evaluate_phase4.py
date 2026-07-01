from stable_baselines3 import SAC
from envs.kassow.reach_env import KassowReachEnv

# ==========================================
# Create Environment
# ==========================================

env = KassowReachEnv(
    use_file_goal=True
)

# ==========================================
# Load Trained SAC Model
# ==========================================

model = SAC.load(
    "models/kassow_sac_phase4.zip"
)

# ==========================================
# Reset Environment
# ==========================================

obs, info = env.reset()

print("\n====================================")
print("Evaluation Started")
print("====================================\n")

# ==========================================
# Run Policy
# ==========================================

for step in range(300):

    action, _ = model.predict(
        obs,
        deterministic=True
    )

    print(f"\n========== STEP {step} ==========")

    print("\nPredicted Action:")
    print(action)

    obs, reward, terminated, truncated, info = env.step(action)

    print("\nDistance:")
    print(round(info["distance"], 4))

    print("\nOrientation Error:")
    print(round(info["orientation_error"], 4))

    print("\nReward:")
    print(round(reward, 4))

    print("\nSuccess:")
    print(info["success"])

    if terminated:

        print("\n==============================")
        print("GOAL REACHED")
        print("==============================")

        break

    if truncated:

        print("\n==============================")
        print("MAX STEPS REACHED")
        print("==============================")

        break

print("\nEvaluation Finished.\n")
