---
## unitreerobotics/unitree_rl_gym
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Provides a reinforcement learning training and deployment framework for Unitree legged and humanoid robots (Go2, G1, H1). Enables training locomotion policies in a physics simulator (MuJoCo-based Gym environment) and deploying them to physical hardware via a sim-to-real workflow.
**How it works:** Built on legged_gym (ETH Zurich quadruped simulation), rsl_rl (reinforcement learning algorithms), and MuJoCo physics engine. Training pipeline runs Python scripts to optimize neural-network policies with reward shaping; trained models are exported and deployed to robots via unitree_sdk2_python over DDS. Deployment supports both Python inference and C++ binaries for real-time control. No specific CPU architecture mentioned; deployment targets Unitree's proprietary robot hardware with network-based communication.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is a Chinese quadruped and humanoid robot manufacturer. The framework is tailored to train and deploy policies on Unitree's current-generation robots (Go2, B2, H1, G1) through its unitree_sdk2_python interface and communicates with robots via DDS middleware.
**Western equivalent:** legged_gym (ETH Zurich Robotics / Leggedrobotics), Isaac Sim + Isaac Manipulator (NVIDIA), MoveIt (Open Robotics)
**Maturity:** Experimental (★ 3722, 627 forks, updated 2025-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_rl_gym
---
