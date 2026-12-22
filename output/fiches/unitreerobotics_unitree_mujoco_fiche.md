---
## unitreerobotics/unitree_mujoco
**Type:** Tool
**Domain:** Edge AI
**Relevance score:** 68/100
**Problem solved:** Enable seamless transfer of control algorithms from simulation to physical Unitree quadruped robots (Go2, B2, H1, G1, AS2) by providing a MuJoCo-based simulator that natively speaks Unitree's low-level SDK2 message protocol (LowCmd, LowState, SportModeState, IMUState), eliminating manual controller porting.
**How it works:** The simulator bridges Unitree SDK2 (C++), unitree_sdk2_python, and unitree_ros2 with MuJoCo physics engine via MJCF robot descriptions and DDS-based message exchange. Two implementations provided: C++ (compiled against unitree_sdk2 and MuJoCo 3.3.6+ linked in ~/.mujoco) and Python (wrapping unitree_sdk2_python). Supports motor-level commands (LowCmd), state feedback (LowState), pose/velocity data (SportModeState), and IMU telemetry. Includes terrain generation utilities and example programs for validation.
**Chinese specificity:** Hosted on GitHub by unitreerobotics (Unitree Robotics, a leading Chinese quadruped robot manufacturer); no particular tie to open-source Chinese standards, chipset vendors, or ecosystems — the project is a simulation bridge for Unitree's proprietary SDK.
**Western equivalent:** Boston Dynamics' Spot simulator (proprietary), Ghost Robotics' simulators (closed-source), Clearpath Robotics' Gazebo integrations for quadrupeds — no direct open-source equivalent combining MuJoCo with low-level motor protocol fidelity to a commercial platform.
**Maturity:** Stable (★ 1352, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
