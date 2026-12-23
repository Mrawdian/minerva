---
## unitreerobotics/unitree_sim_isaaclab [UPDATED]
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 71/100
**Problem solved:** Provide a simulation environment for Unitree humanoid and mobile robots (G1, H2-D, R1-A7-D, etc.) built on NVIDIA Isaac Lab, enabling data collection, teleoperation, model validation, and agent training with the same DDS communication interface as physical robots.
**How it works:** Python-based simulation layer wrapping Isaac Lab 3.0 and Isaac Sim 6.2; supports multiple Unitree robot morphologies (wheeled bases, humanoids, end-effectors: Dex1, Dex3, LinkerHand) through URDF-to-USD conversion; communicates via CycloneDDS (domain 1) using the same message protocol as the physical robot SDK (unitree_sdk2); integrates PyTorch (2.11.0, CUDA 13.0) for inference and training; supports teleoperation via xr_teleoperate module; weights provided for simulation-only validation.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops humanoid and quadruped robots (G1, H1, Go2, B2) and dexterous hands (Dex1, Dex3) that communicate through DDS; this simulator extends their open-source unitree_sdk2 ecosystem, maintaining protocol compatibility so code trained in simulation can transfer to physical hardware.
**Western equivalent:** Isaac Sim / Isaac Lab (NVIDIA), Gazebo (Open Robotics), PyBullet
**Maturity:** Stable (★ 586, 174 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
