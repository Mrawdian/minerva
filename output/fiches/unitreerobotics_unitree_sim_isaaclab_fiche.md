---
## unitreerobotics/unitree_sim_isaaclab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 71/100
**Problem solved:** Provides a simulation environment for Unitree humanoid and mobile robots (H2-D, R1, G1) using NVIDIA Isaac Lab, with DDS-based communication matching real-robot interfaces to enable teleoperation, data collection, and control algorithm validation without requiring physical hardware.
**How it works:** Built on NVIDIA Isaac Lab 3.0 with Isaac Sim 6.2; simulates Unitree robots (G1 29-DoF, G1-D, R1-7A, R1-A7-D, H2-D) with configurable end-effectors (Dex1, Dex3, LinkerHand grippers). Implements DDS (CycloneDDS 0.10.x) for robot command/feedback matching unitree_sdk2 protocol; Python 3.12 with PyTorch 2.11.0 (CUDA 13.0); uses teleimager (image server submodule) for perception data streaming. Task definitions cover home, supermarket, and factory manipulation scenarios with joint-level and whole-body (mobile manipulation) control modes.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) develops the H2-D, R1, and G1 humanoids, G1-D and R1-A7-D mobile manipulators, and Dex1/Dex3 end-effectors; this project extends their open-source unitree_sdk2 (which uses CycloneDDS and UDP/DDS protocols) into a unified simulation framework compatible with both research (Isaac Lab) and production (real-robot DDS topics).
**Western equivalent:** Isaac Sim / Isaac Lab (NVIDIA), Gazebo (Open Robotics), PyBullet (Google DeepMind)
**Maturity:** Stable (★ 586, 174 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
