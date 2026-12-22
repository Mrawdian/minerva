---
## unitreerobotics/unitree_mujoco
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Provides a MuJoCo-based simulator that accepts Unitree SDK2 control programs (LowCmd, LowState, SportModeState, IMUState messages) without modification, enabling validation of motor controllers and state observers before deployment to physical Unitree robots.
**How it works:** The simulator bridges Unitree SDK2 (a DDS-based control framework for Unitree robots) with MuJoCo physics engine. It includes C++ and Python implementations; the C++ version (recommended) uses unitree_sdk2 and mujoco (linked from ~/.mujoco), while the Python version uses unitree_sdk2_python. Robots (Go2, B2, H1, G1, AS2) are described in MJCF format; motor commands are sent via LowCmd messages and state is returned as LowState/SportModeState/IMUState. Currently supports low-level motor control only, with two message IDL schemes: unitree_go (Go2, B2, H1, B2w, Go2w) and unitree_hg (G1, H1-2, AS2).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go2, B2) and humanoids (H1, G1) that communicate via its own DDS-based unitree_sdk2 framework; this simulator is the official tool for validating controllers against Unitree robot models before physical testing.
**Western equivalent:** Gazebo (Open Robotics), CoppeliaSim (Coppelia Robotics), webots (Cyberbotics)
**Maturity:** Stable (★ 1352, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
