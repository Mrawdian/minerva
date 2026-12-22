---
## unitreerobotics/unitree_rl_mjlab
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 77/100
**Problem solved:** Provides a lightweight, modular reinforcement learning framework for training locomotion and motion control policies on Unitree humanoid and quadruped robots using MuJoCo physics simulation, with direct sim-to-real transfer pipeline avoiding dependency on proprietary Isaac Sim infrastructure.
**How it works:** Built on mjlab (MuJoCo + Isaac Lab API subset), integrates RSL-RL 5.4.2 for policy optimization, and supports 8 Unitree robot morphologies (GO2, A2, AS2, G1, R1, H1_2, H2, H2X). Training runs in GPU-accelerated simulation (MuJoCo-Warp 3.11) on Python 3.10–3.13; policies deploy to real robots via proprietary Unitree SDK. Includes SuperMimic motion tracking example (H2X whole-body imitation from 100 motion clips).
**Chinese specificity:** Hosted by unitreerobotics (Unitree Robotics), a Chinese humanoid/quadruped robotics manufacturer; no dependency on HiSilicon, Rockchip, or other Chinese chipset ecosystems—targets general x86/NVIDIA GPU infrastructure. Project is Unitree's proprietary RL research framework with no wider Chinese standards tie-in.
**Western equivalent:** Isaac Lab (NVIDIA), Dreamer (DeepMind), Legged-RL (CMU)
**Maturity:** Stable (★ 770, 259 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_mjlab
---
