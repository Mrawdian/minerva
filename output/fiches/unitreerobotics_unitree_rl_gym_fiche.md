---
## unitreerobotics/unitree_rl_gym
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Provides a reinforcement learning training framework for Unitree quadrupedal and humanoid robots, enabling policy training in NVIDIA Isaac Gym and deployment to both simulators (MuJoCo) and physical robots via the Unitree SDK.
**How it works:** Built on legged_gym (ETH Zurich RSL), the framework uses NVIDIA Isaac Gym for RL training with rsl_rl algorithms, MuJoCo for sim-to-sim validation, and unitree_sdk2_python for real robot deployment. Training targets quadrupeds (Go2) and humanoids (H1, G1) with Python scripts for train, play, and deploy phases. Deployment supports both Python-based inference over DDS/UDP network interfaces and C++ binary wrappers compiled via CMake.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures Go2, B2, H1, G1 and other quadrupedal/humanoid robots; this repository provides the official RL training pipeline integrated with Unitree's proprietary SDK2 for communicating with these robots over DDS.
**Western equivalent:** Isaac Sim RL workflows (NVIDIA), Learning from Demonstrations frameworks in MuJoCo
**Maturity:** Experimental (★ 3722, 627 forks, updated 2025-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_rl_gym
---
