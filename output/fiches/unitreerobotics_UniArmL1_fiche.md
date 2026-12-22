---
## unitreerobotics/UniArmL1
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 74/100
**Problem solved:** Provides a lightweight teleoperation framework for a 6-DOF robotic arm with standardized data collection (joint angles + camera frames at fixed frequency) that integrates directly with imitation learning training pipelines, addressing the gap between hardware teleoperation and downstream ML workflow.
**How it works:** Python-based framework supporting three input modes (VR controller via XRoboToolkit, keyboard, leader-follower) controlling a 6-DOF arm over serial ports (default /dev/ttyACM1, /dev/ttyACM2). Data recording captures joint states and multi-camera streams at configurable Hz (default 50 Hz), outputting datasets compatible with unitree_lerobot (Hugging Face LeRobot fork). Uses URDF models for kinematics and Meshcat for visualization; depends on standard robotics libraries (scipy, numpy) and XRoboToolkit-PC-Service for VR input.
**Chinese specificity:** Hosted on GitHub by unitreerobotics (Unitree Robotics, Chinese robotics company); no particular Chinese chipset vendor or standard tie—purely a software teleoperation/data-collection framework independent of silicon implementation.
**Western equivalent:** LeRobot (Hugging Face), Mobile ALOHA (Stanford — Python teleoperation + data collection for imitation learning), PyBullet + custom teleoperation scripts
**Maturity:** Active (★ 39, 8 forks, updated 2026-08)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/UniArmL1
---
