---
## unitreerobotics/unitree_mujoco
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Enable developers to test and verify Unitree robot control programs in MuJoCo simulation before deployment to physical hardware, bridging unitree_sdk2 / unitree_sdk2_python and MuJoCo through a DDS-based message interface.
**How it works:** The simulator wraps MuJoCo physics with Unitree robot MJCF models and translates unitree_sdk2 DDS messages (LowCmd, LowState, SportModeState, IMUState) into MuJoCo actuation and state readback. Two implementations provided: C++ (using unitree_sdk2 and MuJoCo 3.3.6 as direct dependencies) and Python (using unitree_sdk2_python). Supports Go2, B2, H1, B2w, Go2w (unitree_go IDL) and G1, H1-2, AS2 (unitree_hg IDL); no specific CPU architecture restriction beyond Linux/x86-64 for the simulator host.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) develops quadrupeds (Go2, B2) and humanoids (H1, G1) that use proprietary DDS-based motor control; this simulator allows developers working with unitree_sdk2 to stay within the Unitree ecosystem during the sim-to-real validation cycle.
**Western equivalent:** Isaac Sim (NVIDIA), CoppeliaSim, Gazebo (Open Robotics)
**Maturity:** Stable (★ 1352, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
