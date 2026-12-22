---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable remote teleoperation of Unitree humanoid robots (H1, G1, H2, R1) from XR devices (Apple Vision Pro, Meta Quest 3, PICO 4) by bridging the robot's DDS-based control stack with XR input streams and video feedback over WebRTC.
**How it works:** Python application that runs on a PC paired to the XR headset and the robot. It uses unitree_sdk2_python to communicate with the robot via DDS, integrates the teleimager library for video streaming with PyTurboJPEG compression, and televuer for WebRTC and HTTPS secure connectivity to XR clients. Pinocchio (3.1.0) handles inverse kinematics for arm control from XR hand tracking; NumPy processes sensor data. Supports BrainCo hand controller input alongside native XR hand tracking. Tested on Ubuntu 20.04 and 22.04.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the H1, G1, H2 and R1 humanoid robots and their integral actuators and sensors; this repository is Unitree's official teleoperation framework for these robots.
**Western equivalent:** ROS 2 Humble + standard perception stacks (Open Robotics), which many research institutions use for humanoid teleoperation; no single Western equivalent combines XR device input with a commercial humanoid control stack in one turnkey application
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
