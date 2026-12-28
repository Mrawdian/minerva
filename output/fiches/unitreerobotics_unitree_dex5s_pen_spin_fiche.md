---
## unitreerobotics/unitree_dex5s_pen_spin
**Type:** Application
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Train a dexterous robot hand (Unitree Dex5s) to perform dynamic pen spinning via reinforcement learning using a differentiable world model (SuperMimic), bridging simulation prediction and real-world deployment with contact-aware policy optimization.
**How it works:** The project uses NVIDIA Isaac Lab 3.0 with the Newton physics engine for GPU-accelerated simulation; a differentiable world model learns hand–pen contact dynamics and motion prediction from rollouts. The control policy is trained via reinforcement learning with curriculum learning, contact rewards, and randomization. Deployment uses marker-free RGB-D perception (RealSense D435) with SAM and FoundationPose for real-world state estimation. The codebase is Python, requires CUDA 13.0 and Linux, and includes both training and evaluation scripts.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures the Dex5s hand as a 22-joint dexterous end-effector for robotic manipulation; this repository demonstrates a complete RL training and deployment pipeline specific to Unitree hardware capabilities and the hand's actuator dynamics.
**Western equivalent:** Isaac Gym (NVIDIA), Mobile ALOHA (Stanford) — robotic learning frameworks that combine simulation, world models, and real-world transfer via vision-based perception
**Maturity:** Active (★ 17, 1 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_dex5s_pen_spin
---
