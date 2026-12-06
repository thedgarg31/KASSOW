<div align="center">

# 🦾 KASSOW — Vision-Guided Robotic Grasping

**Perception, hand–eye calibration and reinforcement learning for a Kassow KR0810 7-DOF arm**

![ROS2](https://img.shields.io/badge/ROS2-Humble-22314E?logo=ros&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLO-11s%20%2F%2011n-00FFFF)
![RealSense](https://img.shields.io/badge/Intel%20RealSense-D435-0071C5?logo=intel&logoColor=white)
![MuJoCo](https://img.shields.io/badge/MuJoCo-simulation-0B5FFF)
![Stable-Baselines3](https://img.shields.io/badge/Stable--Baselines3-SAC%20%7C%20PPO-6A1B9A)

*Research internship · Robotics & AI Lab, Eastern International University (Binh Duong, Vietnam) · May – Jul 2026*

</div>

> **Team project.** This is my fork of [`uzairsabir1/KASSOW`](https://github.com/uzairsabir1/KASSOW). My part: the YOLO11 and RealSense perception pipeline, 2D to 3D localisation, ROS2 integration and the SAC experiments in MuJoCo (see *My contribution* at the end). Reported reach errors are from simulation, not the real arm.

---

## Overview

The goal: a robot arm that **sees an object, works out where it is in 3D, and moves to grasp it** — with no hand-coded object positions.

The repository covers the full loop on real hardware and in simulation:

1. **Perception** — YOLO11 detects objects in RealSense D435 colour frames; the aligned depth frame turns each detection into a 3D point.
2. **Calibration** — checkerboard intrinsics + Tsai hand–eye calibration (`cv2.calibrateHandEye`) map camera coordinates into the robot base frame.
3. **Control** — ROS2 Humble nodes publish motion commands to the Kassow controller (visual servoing prototype + linear/joint controllers).
4. **Learning** — Soft Actor-Critic (SAC) reaching policies trained in MuJoCo on the arm's URDF model, and a PPO agent for viewpoint search under occlusion.

> 📝 A research manuscript based on this work is in preparation.

## Architecture

```mermaid
flowchart LR
  subgraph Sense
    CAM[RealSense D435<br/>RGB + depth 640×480 @30fps]
    YOLO[YOLO11 detector]
  end
  subgraph Localise
    ROI[5×5 depth ROI<br/>+ deque smoothing]
    DEPROJ[Deproject to camera XYZ]
    HE[Hand–eye transform<br/>camera → gripper → base]
  end
  subgraph Act
    ROS[ROS2 Humble nodes]
    ARM[Kassow KR0810<br/>7-DOF arm + gripper]
  end
  subgraph Learn["Learn (MuJoCo)"]
    ENV[KassowReachEnv<br/>Gymnasium]
    SAC[SAC policy]
  end
  CAM --> YOLO --> ROI --> DEPROJ --> HE --> ROS --> ARM
  ENV <--> SAC
  SAC -. deploy via bridge .-> ROS
```

## Key techniques

| Problem | Approach |
|---|---|
| Noisy depth at a single pixel | Median over a **5×5 depth region** around the box centre, then a rolling **20-frame deque average** to smooth X/Y/Z so the grasp target stays stable |
| Camera ↔ robot frame | Captured 30 checkerboard/robot-pose pairs; solved camera-to-gripper with **Tsai's method**; validation and re-capture scripts included |
| Learning to reach | Custom Gymnasium env on the arm's MuJoCo model; dense reward `-distance` + `+10` on success (< 3 cm), 200-step episodes; **SAC** (lr 3e-4, buffer 100k, batch 256), trained in phases with random goals |
| Object hidden from camera | **PPO** agent with a discrete action space learns to move the viewpoint, rewarded for visible pixels and a bonus when the object is found |
| Sim → real | `rl_kassow/deployment/` bridges the trained policy to the real arm, with rule-based and linear controllers as safe baselines |

## Repository layout

```text
KASSOW/
├── kassow_ai/
│   ├── perception/        # RealSense streaming, YOLO + depth → 3D coordinates, robot pose listener
│   ├── calibration/       # ArUco marker generation and tests
│   ├── rl_occlusion/      # PPO viewpoint-search environment, training and evaluation
│   └── testing/           # Camera and depth-map sanity checks
├── calibration/
│   ├── scripts/           # Intrinsics, eye-in-hand dataset capture, hand–eye solve, validation
│   ├── dataset/poses/     # 30 robot poses used for calibration
│   └── results/           # camera_to_gripper transform
├── prototype_demo/        # ROS2 visual-servoing grasp demo (vision, servo, gripper, recovery)
└── rl_kassow/
    ├── envs/kassow/       # MuJoCo reach environment (sim + real-robot variants)
    ├── robot/urdf/        # Kassow arm URDF (MuJoCo-ready; source files are named kr1018)
    ├── training/          # SAC training, phases 2–4 and real-robot fine-tuning
    ├── scripts/           # Evaluation, policy viewer, model inspection
    ├── deployment/        # Policy → real-robot bridge and controllers
    └── models/            # Trained SAC checkpoints
```

## Getting started

**Requirements:** Ubuntu 22.04, ROS2 Humble, Python 3.10, Intel RealSense SDK, a CUDA GPU is recommended for YOLO.

```bash
pip install ultralytics pyrealsense2 opencv-python numpy mujoco gymnasium stable-baselines3

# 1. Live detection + 3D coordinates from the RealSense
cd kassow_ai/perception && python yolo_depth.py

# 2. Hand–eye calibration
cd calibration/scripts
python get_intrinsics.py
python capture_eyehand_dataset.py
python run_handeye_calibration.py

# 3. Train / evaluate the SAC reaching policy in MuJoCo
cd rl_kassow
python training/train_phase4.py
python scripts/view_trained_policy.py

# 4. Visual-servoing demo on the real arm (ROS2 sourced)
cd prototype_demo && python main.py
```

## Hardware

| Component | Model |
|---|---|
| Robot arm | Kassow Robots KR0810 (7-DOF collaborative) |
| Camera | Intel RealSense D435 (eye-in-hand) |
| Middleware | ROS2 Humble on Ubuntu 22.04 |

## Team & credits

Built during a research internship at the **Robotics & AI Lab, Eastern International University (EIU), Vietnam**, as a team project. This repository is a fork of the team repo [`uzairsabir1/KASSOW`](https://github.com/uzairsabir1/KASSOW).

**My contribution (Daksh Garg):** YOLO11 + RealSense perception pipeline, 2D → 3D localisation with depth-ROI smoothing, ROS2 integration with control nodes, and SAC grasping experiments in MuJoCo.
