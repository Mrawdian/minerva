---
## unitreerobotics/unitree_lerobot
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Enable training and evaluation of imitation-learning policies on Unitree humanoid and arm robots using the LeRobot framework; convert Unitree teleoperation datasets to LeRobot format and deploy trained models for real-robot inference on G1 and Z1.
**How it works:** Python wrapper around LeRobot (included as a git submodule at commit 0878c68) that adds Unitree-specific data conversion, model deployment, and real-robot evaluation. The `utils/` directory contains data conversion tools to transform Unitree teleoperation datasets (plain JSON + images) into LeRobot dataset v3.0 format; `eval_robot/` runs inference on physical G1 robots via the unitree_sdk2_python library (DDS-based communication). Supports imitation-learning policies including PI05 and GrOOT. No C++, pure Python dependency on LeRobot's PyTorch-based training pipeline.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops humanoid and quadruped robots including the G1 humanoid and dexterous hands (Dex1, Dex3); this repository integrates with the open-source unitree_sdk2_python SDK for DDS communication with G1 and also converts datasets for Z1 arms, with experimental support for Inspire Robots and BrainCo dexterous hands.
**Western equivalent:** None — it is Unitree's integration layer for LeRobot (Hugging Face)
**Maturity:** Stable (★ 797, 147 forks, updated 2026-05)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_lerobot
---
