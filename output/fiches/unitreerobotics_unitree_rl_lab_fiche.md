---
## unitreerobotics/unitree_rl_lab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Provides reinforcement learning training environments for Unitree humanoid and quadruped robots (Go2, H1, G1) built on NVIDIA IsaacLab, with support for sim-to-sim validation using MuJoCo and direct sim-to-real deployment via unitree_sdk2.
**How it works:** The project wraps NVIDIA IsaacLab (GPU-accelerated physics simulation) to define RL training tasks for Unitree robots. It includes Python-based task definitions and configurations for training policies, plus C++ robot controllers (using unitree_sdk2 for hardware communication over DDS and unitree_mujoco for MuJoCo simulation). Supported robots are the quadruped Go2, humanoids H1 and G1-29dof. Deployment uses CMake-compiled controllers that link against unitree_sdk2 to command the real robot via Ethernet.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Go2 quadruped, H1 and G1 humanoid robots, and their own actuators and sensors. The repository integrates Unitree's unitree_sdk2 (which uses DDS for robot communication) and unitree_mujoco for physics-based training and validation.
**Western equivalent:** legged_gym (ETH Zurich), Isaac Gym / Isaac Lab (NVIDIA)
**Maturity:** Stable (★ 1508, 361 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_lab
---
