---
## unitreerobotics/unitree_rl_gym
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Train locomotion policies for Unitree quadruped and humanoid robots (Go2, G1, H1) using reinforcement learning in NVIDIA Isaac Gym, then deploy to physical hardware via sim-to-real transfer or sim-to-sim validation using MuJoCo.
**How it works:** The framework extends ETH Zurich's legged_gym simulator with Unitree robot models (Go2, G1, H1, H1_2). Training uses PPO-based RL in NVIDIA Isaac Gym (Python). Deployment targets real robots via unitree_sdk2_python (DDS/CycloneDDS for current robots) or legacy unitree_legged_sdk (UDP for older platforms). Validation can route policies through MuJoCo for sim-to-sim checks. Deployment also includes C++ bindings for direct hardware control on robots with onboard compute.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the Go2, B2, H1, and G1 robots. The repository provides training and deployment infrastructure specifically for Unitree's proprietary actuators, sensor interfaces, and DDS-based communication stack (unitree_sdk2).
**Western equivalent:** Isaac Lab (NVIDIA), legged_gym (ETH Zurich), DeepMimic training infrastructure (OpenAI/Google DeepMind)
**Maturity:** Experimental (★ 3722, 627 forks, updated 2025-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_rl_gym
---
