---
## unitreerobotics/unitree_mujoco
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Provide a MuJoCo-based simulator that exposes the same DDS message interface as Unitree robots, allowing control programs written with unitree_sdk2, unitree_sdk2_python, or unitree_ros2 to be tested in simulation before running on the real robot.
**How it works:** The simulator wraps MuJoCo (Google DeepMind's physics engine) with a DDS middleware layer that mirrors the real robot's low-level and state message types (LowCmd, LowState, SportModeState, IMUState). Only low-level control is supported, and SportModeState stays readable in the simulator whereas on the real robot it is no longer readable once its built-in motion service is off. Two implementations are provided: C++ (recommended, using unitree_sdk2 and MuJoCo 3.3.6) and Python (unitree_sdk2_python). MJCF robot model files for Go2, B2, H1, G1, and AS2 are included; a terrain generation tool enables complex sim scenarios.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1, AS2) that communicate via unitree_sdk2 over DDS; this simulator directly targets those robots' message protocols and hardware configurations.
**Western equivalent:** None — it is Unitree's DDS bridge for MuJoCo (Google DeepMind)
**Maturity:** Stable (★ 1355, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
