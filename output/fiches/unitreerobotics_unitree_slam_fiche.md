---
## unitreerobotics/unitree_slam
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 53/100
**Problem solved:** Provides a C++ interface and example code to integrate SLAM (Simultaneous Localization and Mapping) functionality with Unitree robots (H1 humanoid shown in demo). Abstracts communication over Unitree's network protocol to enable real-time pose estimation and mapping on the robot platform.
**How it works:** The repository contains a CMake-based build system targeting Unitree robots, linking against precompiled libraries in `unitree_robotics/lib/` organized by CPU architecture (x86_64, ARM, etc.). The demo (`demo_h1`) communicates over Ethernet (parameter: network interface name) to query the robot's state. No inference engine or model files are included; the SLAM computation occurs either on-robot or on a connected compute node. Written in C++ and relies on Unitree's proprietary SDK binaries for robot communication.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1). This repository provides the SLAM integration interface for Unitree's robot fleet, complementing the unified SDK (unitree_sdk2 for newer robots via DDS) used to command and query robot state.
**Western equivalent:** Boston Dynamics SDK (Boston Dynamics), Open Robotics ROS 2 nav2 SLAM stack (Open Robotics)
**Maturity:** Active (★ 2, 3 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_slam
---
