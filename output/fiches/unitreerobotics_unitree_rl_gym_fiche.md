---
## unitreerobotics/unitree_rl_gym
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Train reinforcement learning policies for Unitree legged robots (Go2, B2, H1, G1) in simulation using Isaac Gym, then deploy trained policies to physical hardware or other simulators via a standard Sim2Real workflow.
**How it works:** The framework extends ETH Zurich's legged_gym with robot-specific configs (task definitions, terrain parameters, reward functions) for Unitree quadrupeds and humanoids. Training runs in NVIDIA Isaac Gym with PyTorch-based RL algorithms (rsl_rl). Policies are validated in MuJoCo via deploy_mujoco for sim-to-sim transfer, then deployed to real robots via deploy_real (Python + unitree_sdk2_python over DDS for newer robots, or UDP for legacy models) and optional C++ wrappers. Main language: Python for training/inference; C++ for real-time hardware deployment.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the Go2, H1, G1, and B2 robots that this codebase targets. The deployment pipeline integrates Unitree's unitree_sdk2_python to communicate with these robots over DDS.
**Western equivalent:** Isaac Lab (NVIDIA), Gym + baselines3 / Stable-Baselines3, MobileRobots ROS packages
**Maturity:** Experimental (★ 3722, 627 forks, updated 2025-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_rl_gym
---
