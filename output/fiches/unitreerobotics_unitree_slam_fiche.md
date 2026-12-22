---
## unitreerobotics/unitree_slam
**Type:** Library
**Domain:** Robotics
**Relevance score:** 53/100
**Problem solved:** Provide a software interface for SLAM (Simultaneous Localization and Mapping) integration on Unitree quadruped and humanoid robots (H1, Go2, B2). Encapsulates perception-to-control communication over the robot's standard DDS messaging layer.
**How it works:** C++ library wrapping SLAM node interfaces compatible with Unitree's unitree_sdk2, which uses CycloneDDS for inter-process communication. Build system is CMake; binary dependencies are pre-compiled for x86_64 and ARM64 (detected via uname -m). Network interface selection (e.g., eth0) is exposed at demo startup. No explicit GPU/NPU or vision codec is mentioned; to be confirmed whether visual odometry or loop closure runs on-robot or offboard.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped (Go1, Go2, B1, B2) and humanoid (H1, G1) robots. This repository integrates SLAM perception into their current robotics SDK stack, which communicates via DDS and UDP protocols specific to Unitree platforms.
**Western equivalent:** ROS 2 Navigation Stack (Open Robotics), LOAM/LIO-SAM (CMU/MIT, university reference), Cartographer (Google)
**Maturity:** Active (★ 2, 3 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_slam
---
