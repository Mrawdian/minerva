---
## unitreerobotics/unitree_rl_lab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Provides reinforcement learning training environments and sim-to-real deployment tools for Unitree humanoid and quadruped robots (Go2, H1, G1). Bridges IsaacLab simulation with real robot control via unitree_sdk2 DDS communication.
**How it works:** Built on IsaacLab (NVIDIA's physics simulation and RL framework) for training policies in simulation. Includes Python environments for Go2, H1, and G1-29dof robots. Sim2Sim uses MuJoCo physics engine via unitree_mujoco. Sim2Real deploys trained policies through C++ robot controllers compiled against unitree_sdk2, communicating with on-board robot firmware over DDS and Ethernet. Requires conda environment with Isaac Lab and Python installed.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures Go2, H1, and G1 humanoid robots that use their proprietary DDS-based unitree_sdk2 for firmware communication, distinguishing this from Western robot SDKs that typically rely on ROS or proprietary middlewares.
**Western equivalent:** Boston Dynamics SDK (Boston Dynamics), Learning from Demonstrations (LfD) in Gazebo (Open Robotics), Isaac Sim RL examples (NVIDIA)
**Maturity:** Stable (★ 1508, 361 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_lab
---
