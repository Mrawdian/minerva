---
## unitreerobotics/unitree_rl_mjlab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Train locomotion and motion-tracking policies for Unitree robots (GO2, G1, H1_2, H2, H2X, A2, AS2, R1) in MuJoCo simulation and deploy them to physical hardware. Provides abstractions and reference implementations for velocity tracking and whole-body motion imitation tasks.
**How it works:** Built on mjlab (a lightweight RL framework combining Isaac Lab's API with MuJoCo physics), it uses Python 3.10–3.13 with RSL-RL 5.4.2 for policy optimization. Training runs against MuJoCo 3.11 / MuJoCo-Warp physics simulation; trained policies are replayed and deployed to real Unitree robots via the Unitree SDK. The supermimic branch adds whole-body motion tracking using the SuperMimic algorithm for multi-motion-clip generalization.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the GO2, G1, H1_2, H2, and H2X quadruped and humanoid robots, which are the exclusive target platforms. This repository provides the official reference training and deployment framework for these robots.
**Western equivalent:** legged_gym (ETH Zurich Robotics and Systems Lab) with Isaac Gym (ETH Zurich), Diffusion Policy (Columbia University), Mobile ALOHA (Stanford) — though those target different robot morphologies or sim environments
**Maturity:** Stable (★ 770, 259 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_mjlab
---
