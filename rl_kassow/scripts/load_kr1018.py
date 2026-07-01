import mujoco

urdf_path = "/home/uzi/rl_kassow/robot/urdf/kr1018_mujoco.urdf"

try:
    model = mujoco.MjModel.from_xml_path(urdf_path)

    print("SUCCESS")
    print("Bodies :", model.nbody)
    print("Joints :", model.njnt)
    print("Geoms  :", model.ngeom)

except Exception as e:
    print("FAILED")
    print(e)
