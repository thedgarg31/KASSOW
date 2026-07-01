import mujoco

model = mujoco.MjModel.from_xml_path(
    "/home/uzi/rl_kassow/robot/urdf/kr1018_mujoco.urdf"
)

print("\nBodies:")
for i in range(model.nbody):
    print(i, mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_BODY, i))

print("\nJoints:")
for i in range(model.njnt):
    print(i, mujoco.mj_id2name(model, mujoco.mjtObj.mjOBJ_JOINT, i))
