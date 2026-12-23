---
## unitreerobotics/unitree_mujoco
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Provide a MuJoCo-based simulator that exposes the same DDS message interface as Unitree robots, allowing control programs written with unitree_sdk2, unitree_sdk2_python, or unitree_ros2 to run unchanged between simulation and real hardware without code modification.
**How it works:** The simulator wraps MuJoCo (Google DeepMind's physics engine) with a DDS middleware layer that mirrors the real robot's low-level and sport-mode message types (LowCmd, LowState, SportModeState, IMUState). Two implementations are provided: C++ (recommended, using unitree_sdk2 and MuJoCo 3.3.6) and Python (unitree_sdk2_python). MJCF robot model files for Go2, B2, H1, G1, and AS2 are included; a terrain generation tool enables complex sim scenarios.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1, AS2) that communicate via unitree_sdk2 over DDS; this simulator directly targets those robots' message protocols and hardware configurations.
**Western equivalent:** None — it is Unitree's DDS bridge for MuJoCo (Google DeepMind)
**Maturity:** Stable (★ 1355, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
