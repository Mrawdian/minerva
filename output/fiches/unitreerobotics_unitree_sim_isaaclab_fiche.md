---
## unitreerobotics/unitree_sim_isaaclab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 71/100
**Problem solved:** Provide a simulation environment for Unitree humanoid and mobile-manipulation robots (G1, H2-D, R1 series) that mirrors real-robot DDS communication and control interfaces, enabling code reuse between simulation and hardware during algorithm development and teleoperation-based data collection.
**How it works:** Built on NVIDIA Isaac Lab 3.0 and Isaac Sim 6.2, the project wraps Unitree robots (H2-D, R1-A7-D, R1-7A, G1-D, G1 29-DoF) as simulation tasks with matching DDS topic subscriptions/publications. Python 3.12, PyTorch 2.11.0 (CUDA 13.0), and CycloneDDS 0.10.x handle communication. Supports multiple end-effectors (Dex1/Dex2-5/Dex3 grippers, LinkerHand) and scene variants (home, supermarket, factory); includes motion replay, data generation, and integration hooks for teleoperation via xr_teleoperate and agent-based learning frameworks.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) produces the target hardware: wheeled-base and humanoid platforms (G1, H2-D, R1 series) and their custom actuators. The simulator uses CycloneDDS, the same middleware deployed on current Unitree robots (Go2, B2, H1, G1) for real-time control.
**Western equivalent:** Spot Sim (Boston Dynamics), Gazebo (Open Robotics), PyBullet (Bullet Physics), MuJoCo (DeepMind)
**Maturity:** Stable (★ 586, 174 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sim_isaaclab
---
