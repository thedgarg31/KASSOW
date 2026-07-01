from stable_baselines3 import SAC

from envs.kassow.reach_env import KassowReachEnv


env = KassowReachEnv()

model = SAC(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=3e-4,
    buffer_size=100000,
    batch_size=256,
)

model.learn(
    total_timesteps=300000
)

model.save(
    "models/kassow_sac_phase3"
)

print("Phase 3 Training Finished")
