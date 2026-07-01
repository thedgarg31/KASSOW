import mujoco
import numpy as np

model = mujoco.MjModel.from_xml_path(
    "/home/uzi/rl_kassow/robot/urdf/kr1018_mujoco.urdf"
)

data = mujoco.MjData(model)

mujoco.mj_forward(model, data)

print("qpos shape:", data.qpos.shape)
print("qvel shape:", data.qvel.shape)

print("\nqpos:")
print(np.round(data.qpos, 4))

print("\nqvel:")
print(np.round(data.qvel, 4))
