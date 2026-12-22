---
## unitreerobotics/R1-7A
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Enable teleoperation and imitation learning data collection for Unitree R1-7A single and dual-arm manipulators using PICO VR hand controllers, with synchronized multi-camera recording and trajectory replay in simulation or on real hardware.
**How it works:** Python-based teleoperation framework that connects PICO VR hand poses to Unitree R1-7A arm kinematics via relative pose tracking; records joint commands, motor feedback, and multi-camera streams to MCAP format; replays trajectories in MuJoCo simulation or on real hardware at 90 Hz control frequency and 30 Hz image observation frequency. Uses XRoboToolkit for XR input, Placo for inverse kinematics, MuJoCo for simulation, and Unitree SDK libraries for arm and gripper (Dex1) control over serial/485 interfaces.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the R1-7A seven-axis arm, Dex1 end-effector gripper, and proprietary motor controllers with integrated 485 serial communication; this repository demonstrates data collection for training imitation learning policies on Unitree hardware.
**Western equivalent:** Mobile ALOHA (Stanford) — teleoperation and trajectory replay for dual-arm manipulation with VR interface; LeRobot (Hugging Face) — data collection and policy training framework for robot learning; Isaac Lab (NVIDIA) — robot simulation and control environment
**Maturity:** Active (★ 13, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/R1-7A
---
