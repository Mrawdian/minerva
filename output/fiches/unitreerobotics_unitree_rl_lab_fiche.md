---
## unitreerobotics/unitree_rl_lab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Provides reinforcement learning training environments for Unitree humanoid and quadruped robots (Go2, H1, G1) built on NVIDIA Isaac Lab, enabling policy development and sim-to-real transfer via compiled C++ controllers.
**How it works:** The repository defines robot morphologies and RL tasks in Python using Isaac Lab's simulation framework; policies are trained in GPU-accelerated simulation, exported, and compiled into C++ control binaries via unitree_sdk2 (which uses DDS for real-time robot communication). Training leverages PyTorch within Isaac Lab; deployment is validated first in MuJoCo (unitree_mujoco) for sim-to-sim checks, then transferred to real robots over Ethernet. The codebase is Python + C++ with CMake build scripts.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs the Go2, H1, and G1 robots, which are controlled via unitree_sdk2 (Unitree's open-source SDK using DDS middleware). This lab integrates Unitree's modular actuators and sensor stack into NVIDIA's physics engine for humanoid and quadruped control research.
**Western equivalent:** None — it is Unitree's task package for Isaac Lab (NVIDIA)
**Maturity:** Stable (★ 1508, 361 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_lab
---
