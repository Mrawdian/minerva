---
## unitreerobotics/UniArmL1
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 74/100
**Problem solved:** Provides a lightweight teleoperation framework for a 6-DOF robotic arm with three control modes (VR controller, keyboard, leader-follower) and standardized data collection pipeline that integrates directly with imitation learning training via unitree_lerobot.
**How it works:** Python-based teleoperation system supporting VR input (via XRoboToolkit on Pico VR headsets), keyboard input, and physical leader-arm mirroring. Data collection records joint angles and camera images at configurable frequency (default 50 Hz) to disk. Uses URDF models for arm kinematics and Meshcat for optional 3D visualization. Serial communication (RS-232/USB-to-serial) connects to UniArmL1 arm hardware; collected datasets are formatted for direct consumption by unitree_lerobot (HuggingFace LeRobot framework).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is a Chinese quadruped and humanoid robot manufacturer. The UniArmL1 is Unitree's own open-source 6-DOF arm with 3D-printable components and integration into the Unitree ecosystem; datasets collected feed into unitree_lerobot, Unitree's imitation learning pipeline.
**Western equivalent:** PyBullet with teleoperation extensions (CMU), Pybind11 robotics bindings (open-source), Mobile ALOHA teleoperation codebase (Stanford)
**Maturity:** Active (★ 39, 8 forks, updated 2026-08)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/UniArmL1
---
