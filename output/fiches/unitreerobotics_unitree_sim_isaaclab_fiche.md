---
## unitreerobotics/unitree_sim_isaaclab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 71/100
**Problem solved:** Provides a simulation platform for Unitree robots (wheeled bases, humanoids, manipulators with dexterous hands) built on NVIDIA Isaac Lab, enabling data collection, teleoperation integration, and policy validation without requiring physical hardware.
**How it works:** Built on Isaac Lab 3.0 and Isaac Sim 6.2, the simulator runs in Python 3.12 with PyTorch 2.11 (CUDA 13.0) and communicates over CycloneDDS (same protocol as physical Unitree robots via unitree_sdk2). Supports multiple robot configurations (H2-D, R1-A7-D, R1-7A, G1-D, G1 29-DoF) with optional end-effectors (Dex1, Dex3 grippers, LinkerHand O6). Includes task environments for home, supermarket, and factory scenes; can integrate with xr_teleoperate for teleoperation-based data collection. URDF models are converted to USD and cached by Isaac Sim.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the robot platforms (G1 humanoid, R1 wheeled manipulator, H2-D wheeled base, various dexterous hands). The simulator targets Unitree's proprietary robots and uses CycloneDDS, the same middleware stack as the real robots' unitree_sdk2.
**Western equivalent:** Gazebo (Open Robotics), Drake (Toyota Research Institute), LeRobot data/sim infrastructure (Hugging Face)
**Maturity:** Stable (★ 586, 174 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
