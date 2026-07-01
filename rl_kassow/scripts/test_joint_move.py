from envs.kassow.reach_env import KassowReachEnv

env = KassowReachEnv()

print("Before:")
print(env.data.qpos)

env.data.qpos[0] = 0.2

print("\nAfter:")
print(env.data.qpos)
