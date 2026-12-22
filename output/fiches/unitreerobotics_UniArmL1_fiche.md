---
## unitreerobotics/UniArmL1
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 74/100
**Problem solved:** Provide a lightweight 6-DOF manipulator teleoperation framework with standardized data collection for imitation learning. Collected datasets integrate directly with unitree_lerobot for training and deployment without manual preprocessing.
**How it works:** Python-based teleoperation system supporting three input modes (VR controller via XRoboToolkit app, keyboard, leader-follower dual-arm) communicating with the UniArmL1 arm over serial ports. Records joint angles and camera frames at configurable frequency (default 50 Hz) into standard datasets compatible with Hugging Face LeRobot. Uses URDF for arm kinematics and Meshcat for visualization; depends on PyBullet/Drake-compatible tools for simulation.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped robots, humanoids, and the Z1 manipulator; UniArmL1 is a lightweight 6-DOF open-source arm design that extends Unitree's robotics ecosystem. Data pipeline integrates with unitree_lerobot, Unitree's imitation learning fork of Hugging Face LeRobot.
**Western equivalent:** Isaac Gym with manipulation tasks (NVIDIA), Mobile ALOHA teleoperation codebase
**Maturity:** Active (★ 39, 8 forks, updated 2026-08)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/UniArmL1
---
