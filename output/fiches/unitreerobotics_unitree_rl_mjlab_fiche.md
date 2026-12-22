---
## unitreerobotics/unitree_rl_mjlab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Train reinforcement learning policies for Unitree legged robots (GO2, G1, H1_2, H2, H2X, A2, AS2, R1) in MuJoCo simulation and deploy them to real hardware via sim-to-real transfer. Provides a lightweight alternative to NVIDIA Isaac Gym by combining mjlab's modular RL abstractions with MuJoCo-Warp physics.
**How it works:** Built on mjlab (which adapts Isaac Lab's API to MuJoCo), uses MuJoCo 3.11 and MuJoCo-Warp for physics simulation, integrates RSL-RL 5.4.2 for policy optimization. Training uses reward-driven agent interaction; policies are saved as PyTorch models (.pt checkpoints) and replayed in simulation ('Play' phase) before deployment to Unitree robots. Supports Python 3.10–3.13; no low-level embedded code or specific CPU architectures are cited.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures legged and humanoid robots (GO2, G1, H1, H2, A2, AS2, R1) with proprietary actuators and sensors. This repository provides RL training infrastructure specifically for Unitree robot platforms, enabling sim-to-real policy transfer to real Unitree hardware.
**Western equivalent:** legged_gym (ETH Zurich), Isaac Gym / Isaac Lab (NVIDIA), Diffusion Policy deployment framework (Columbia University)
**Maturity:** Stable (★ 770, 259 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_mjlab
---
