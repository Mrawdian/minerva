---
## unitreerobotics/unitree_lerobot
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Enable training and inference of imitation learning policies on Unitree humanoid and dexterous-hand robots using the LeRobot framework, with dataset conversion utilities and real-world deployment validation for G1, Dex1, Dex3, and other Unitree end-effectors.
**How it works:** The repository forks LeRobot (Hugging Face's imitation learning framework) at commit 0878c68 and adds Unitree-specific modules: data conversion tools for multi-robot dataset alignment, inference verification via unitree_sdk2_python (DDS-based communication), and integration with Isaac Lab simulation for Unitree robots. Main components are the LeRobot training loop (Python, PyTorch), Unitree SDK for real-time robot control, and replay/evaluation scripts for G1 humanoid and Dex1/Dex3 hands. Supports LeRobot dataset version 2.0+, v3.0, and policies including PI05 and GROOT.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (G1, B2, H1, etc.) and dexterous hand end-effectors (Dex1, Dex3); this repository provides training and deployment infrastructure for imitation learning on their hardware using the DDS middleware protocol standardized in unitree_sdk2.
**Western equivalent:** Isaac Lab (NVIDIA) with robot-specific teleoperation and imitation learning examples (NVIDIA), Mobile ALOHA codebase (Stanford), Dex-RL/ALOHA derivatives for multi-arm control
**Maturity:** Stable (★ 797, 147 forks, updated 2026-05)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_lerobot
---
