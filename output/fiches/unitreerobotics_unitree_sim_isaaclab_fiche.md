---
## unitreerobotics/unitree_sim_isaaclab
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 71/100
**Problem solved:** Provide a simulation environment for Unitree robots (H2-D, R1-A7-D, R1-7A, G1-D, G1 29-DoF) that replicates real robot DDS communication interfaces, enabling code reuse between simulation and hardware, teleoperation-based data collection, and reinforcement learning validation without modifying control code.
**How it works:** Built on NVIDIA Isaac Lab 3.0 and Isaac Sim 6.2, implemented in Python 3.12 with PyTorch 2.1.1 (CUDA 13.0). Supports multiple Unitree robot morphologies with URDF-to-USD conversion, end-effector variants (Dex1/Dex2-5/Dex3 grippers, LinkerHand O6), and CycloneDDS topic mirroring (`rt/lowcmd`, `rt/highcmd`) matching real robot DDS domain 1. Includes task definitions for home, supermarket, and factory scenes; integrates with xr_teleoperate for teleoperation data collection and teleimager (image server submodule) for visual feedback.
**Chinese specificity:** Hosted by unitreerobotics (Unitree subsidiary); no particular Chinese chipset or standard compliance beyond the author being a Chinese robotics company. The project targets general Linux/CUDA infrastructure rather than Chinese-specific components or compliance frameworks.
**Western equivalent:** NVIDIA Omniverse Isaac Sim (vendor reference implementation), Gazebo (open-source robot simulator), V-REP/CoppeliaSim
**Maturity:** Stable (★ 586, 174 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
