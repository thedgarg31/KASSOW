import mujoco
import numpy as np

model = mujoco.MjModel.from_xml_path(
    "/home/uzi/rl_kassow/robot/urdf/kr1018_mujoco.urdf"
)

data = mujoco.MjData(model)

mujoco.mj_forward(model, data)

print("Body positions:\n")

for i in range(model.nbody):
    name = mujoco.mj_id2name(
        model,
        mujoco.mjtObj.mjOBJ_BODY,
        i
    )

    print(
        i,
        name,
        np.round(data.xpos[i], 4)
    )
