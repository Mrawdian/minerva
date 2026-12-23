---
## unitreerobotics/unitree_rl_gym
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Train locomotion policies for Unitree quadruped and humanoid robots (Go2, H1, H1_2, G1) in NVIDIA Isaac Gym using reinforcement learning, then deploy trained policies to physical robots via DDS communication.
**How it works:** Python-based training framework built on legged_gym (ETH Zurich) and NVIDIA Isaac Gym; uses PPO-style RL algorithms via rsl_rl (Robotic Systems Lab). Training generates policies in PyTorch; deployment path uses unitree_sdk2_python (DDS middleware) to communicate with physical robots over Ethernet. MuJoCo included only for sim-to-sim validation. Single C++ example for G1 uses LibTorch for inference; primary deployment remains Python.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the quadruped Go2 and humanoid H1/G1 robots that this framework targets. The repository integrates Unitree's unitree_sdk2_python to deploy trained policies to these robots over DDS.
**Western equivalent:** None — it is Unitree's own adaptation of legged_gym (ETH Zurich)
**Maturity:** Experimental (★ 3722, 626 forks, updated 2025-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_rl_gym
---
