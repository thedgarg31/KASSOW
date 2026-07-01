from stable_baselines3 import SAC
from stable_baselines3.common.monitor import Monitor

from envs.kassow.reach_env import KassowReachEnv


env = Monitor(
    KassowReachEnv()
)

model = SAC(
    policy="MlpPolicy",
    env=env,
    verbose=1,
    learning_rate=3e-4,
    buffer_size=100000,
    batch_size=256,
    gamma=0.99,
    tau=0.005,
    train_freq=1,
    gradient_steps=1,
)

print("Starting Phase 4 Training...")

model.learn(
    total_timesteps=100000
)

model.save(
    "models/kassow_sac_phase4"
)

print(
    "Saved -> models/kassow_sac_phase4.zip"
)
