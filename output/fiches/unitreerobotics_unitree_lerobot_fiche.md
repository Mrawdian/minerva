---
## unitreerobotics/unitree_lerobot
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Adapt the LeRobot imitation-learning framework to train and validate policies on Unitree humanoid and dexterous-hand data, converting proprietary collection formats to LeRobot's dataset structure and evaluating trained models on real G1 robots.
**How it works:** The repository wraps LeRobot (Python, PyTorch) as a git submodule and adds Unitree-specific modules: `utils/` for data conversion from Unitree teleoperation datasets, and `eval_robot/` for inference on G1 hardware via unitree_sdk2_python (DDS-based communication). Policies supported include pi05 and groot from LeRobot. Evaluation includes simulation verification via unitree_sim_isaaclab (NVIDIA Isaac Lab). The codebase targets Unitree G1 humanoid, Dex1/Dex3 dexterous hands, Z1 arms, and legacy Inspire1/BrainCo hands.
**Chinese specificity:** Unitree Robotics (Hangzhou) is a leading manufacturer of quadruped and humanoid robots (Go1, Go2, A1, B1, B2, H1, G1) and dexterous end-effectors. This repository integrates training pipelines for Unitree's proprietary teleoperation data, using their open-source unitree_sdk2_python SDK which communicates via DDS, and validates policies on real Unitree hardware unavailable outside their ecosystem.
**Western equivalent:** None — it is Unitree's integration layer for LeRobot (Hugging Face)
**Maturity:** Stable (★ 797, 147 forks, updated 2026-05)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_lerobot
---
