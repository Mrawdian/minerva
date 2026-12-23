---
## unitreerobotics/unitree_lerobot
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Enable training and deployment of imitation-learning policies on Unitree humanoid and dexterous-hand robots using the LeRobot framework, with data conversion from Unitree's teleoperation format and real-robot evaluation on G1.
**How it works:** The repository wraps Hugging Face's LeRobot (included as a git submodule at commit 0878c68) with Unitree-specific modules: a data-conversion utility (utils/) that transforms teleoperation JSON + images into LeRobot dataset v3.0 format, and an inference harness (eval_robot/) that runs trained policies on a G1 humanoid via unitree_sdk2_python over DDS. Policies supported include Diffusion Policy, PI05, and GRooT. Main languages are Python and C++; dependencies include LeRobot (PyTorch), unitree_sdk2_python (DDS client), and optionally unitree_sim_isaaclab for sim validation.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the G1 humanoid, the Z1 arm, and dexterous hands (Dex1, Dex3) with proprietary actuators; this repository integrates those platforms' motion capture and control via the company's unitree_sdk2_python DDS middleware. Support for third-party hands (Inspire RH56, BrainCo) is also included.
**Western equivalent:** None — it is Unitree's integration layer for LeRobot (Hugging Face)
**Maturity:** Stable (★ 797, 147 forks, updated 2026-05)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_lerobot
---
