---
## unitreerobotics/R1-7A
**Type:** Application
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Enable teleoperation of single and dual 7-axis robot arms (R1-7A) using PICO VR controllers with synchronized multi-camera recording and trajectory replay in simulation or on real hardware.
**How it works:** Python-based teleoperation framework using PICO XR controllers for arm pose tracking via XRoboToolkit; records joint states and multi-camera feeds to MCAP format; supports MuJoCo simulation and real-time hardware replay at 90 Hz control loop and 30 Hz camera observation. Dependencies include Unitree SDK, MuJoCo, ROS2 (conda environment), and 4-channel USB-to-485 serial modules for hardware communication.
**Chinese specificity:** Developed by Unitree Robotics, a Chinese manufacturer of quadruped and humanoid robotic systems; targets proprietary Unitree R1-7A arms and Dex1 grippers. No compliance with mainland standards cited; primary integration is with Unitree's own motor SDK and hardware ecosystems.
**Western equivalent:** No known direct equivalent — specific to Unitree hardware; loosely comparable to Teleoperation frameworks for UR / ABB arms via ROS, but Unitree's integration with PICO XR and MCAP-based data capture is distinct.
**Maturity:** Active (★ 13, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/R1-7A
---
