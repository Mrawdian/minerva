---
## unitreerobotics/unitree_rl_lab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Provides reinforcement learning training environments for Unitree humanoid and quadruped robots (Go2, H1, G1) built on NVIDIA's IsaacLab simulator, with support for sim-to-sim validation via MuJoCo and sim-to-real deployment via unitree_sdk2.
**How it works:** Python-based RL environments built on IsaacLab (which wraps Isaac Sim); includes robot models for Go2, H1, and G1-29dof; trains policies using reinforcement learning; validates across MuJoCo simulator; deploys via C++ robot controllers (compiled with CMake) that communicate with hardware over DDS through unitree_sdk2. Dependencies: libyaml-cpp, libboost, Eigen, libspdlog, libfmt, unitree_sdk2, unitree_mujoco.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is the maker of Go2, H1, and G1 humanoid robots; this repository provides the official RL training framework for Unitree's proprietary legged and humanoid platforms via their open-source unitree_sdk2.
**Western equivalent:** legged_gym (ETH Zurich), Isaac Gym / Isaac Lab (NVIDIA)
**Maturity:** Stable (★ 1508, 361 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_lab
---
