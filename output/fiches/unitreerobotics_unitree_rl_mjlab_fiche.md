---
## unitreerobotics/unitree_rl_mjlab
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 77/100
**Problem solved:** Train and deploy reinforcement learning policies for Unitree quadruped and humanoid robots using MuJoCo physics simulation, with integrated sim-to-real transfer via mjlab (combining Isaac Lab's API with MuJoCo). Supports whole-body motion tracking for humanoids like H2X via SuperMimic.
**How it works:** Python-based RL training framework built on mjlab v1.6.0 and MuJoCo-Warp 3.11, using RSL-RL 5.4.2 for policy optimization. Workflow: train agent in MuJoCo simulation via PPO-like methods, replay policies, then deploy directly to Unitree robots (GO2, A2, AS2, G1, R1, H1_2, H2, H2X) through unitree_sdk2 or unitree_legged_sdk. Supports multi-GPU training via PyTorch; Python 3.10–3.13 required.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is the maker of the target quadruped and humanoid robots (GO2, G1, H1_2, H2, H2X). The repository integrates with Unitree's native robot SDKs (unitree_sdk2 DDS-based for newer robots) for real-world deployment.
**Western equivalent:** Isaac Lab (NVIDIA), Dreamer (DeepMind), MuJoCo gym environments (Google DeepMind)
**Maturity:** Stable (★ 770, 259 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_rl_mjlab
---
