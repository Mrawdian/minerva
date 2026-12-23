---
## unitreerobotics/unitree_rl_mjlab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Train reinforcement learning policies for Unitree legged and humanoid robots using MuJoCo physics simulation, then deploy trained policies to real hardware through sim-to-real transfer. Provides task-specific environments (velocity tracking, motion imitation) and an end-to-end workflow from simulation through real-world execution.
**How it works:** Built on mjlab, which wraps MuJoCo-Warp physics simulation with an Isaac Lab-style API for task definition and training. Training uses RSL-RL (reinforcement learning library) with PyTorch on CPU/GPU, running 4096+ parallel environments. Supports 8 Unitree robot morphologies: GO2, A2, AS2, G1, R1, H1_2, H2, H2X. The workflow is Train (MuJoCo sim) → Play (policy replay) → Sim2Real (deploy to actual robots via Unitree SDK). Python 3.10–3.13; MuJoCo 3.11, RSL-RL 5.4.2.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (GO2, G1, H1, H2 series) for which this repository provides reinforcement learning training infrastructure. Policies trained here are deployed via Unitree's own unitree_sdk2 (DDS-based communication stack) to production robots.
**Western equivalent:** None — it is Unitree's task package for mjlab
**Maturity:** Stable (★ 770, 260 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_mjlab
---
