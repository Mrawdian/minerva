---
## unitreerobotics/R1-7A
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Provides a teleoperation framework for Unitree R1-7A single and dual 7-axis arms equipped with Dex1 grippers, controlled via PICO VR hand controllers, with synchronized multi-camera recording and trajectory replay in simulation or real hardware.
**How it works:** Python-based teleoperation system using PICO hand-controller input to track arm end-effector pose, commanding seven-axis joints and gripper via serial 485 communication (90 Hz control loop, 30 Hz camera observation). Collects multi-camera streams and joint telemetry into MCAP format for offline replay; supports MuJoCo-based simulation for trajectory verification without real hardware. Dependencies include Unitree's arm/gripper SDKs, XRoboToolkit (PICO client library), Placo (kinematics), and MuJoCo; runs on x86 Linux with conda Python environment.
**Chinese specificity:** Unitree Robotics (Hangzhou) developed the R1-7A seven-axis arm and Dex1 gripper end-effectors; this framework directly targets these proprietary actuators and their serial-485-based control protocol. The repository leverages MuJoCo simulation and XRoboToolkit integration for the VR interface layer.
**Western equivalent:** Mobile ALOHA (Stanford) — teleoperation SDK for dual arms with multi-camera recording and replay, Stretch Body (Hello Robot) — teleoperation framework for modular arms, Isaac Manipulator (NVIDIA) — simulation-based arm control SDK
**Maturity:** Active (★ 13, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/R1-7A
---
