---
## unitreerobotics/unitree_slam
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 53/100
**Problem solved:** Provides a C++ interface and example code to integrate SLAM (Simultaneous Localization and Mapping) functionality into Unitree humanoid and quadruped robots over Ethernet. Demonstrates how to communicate with robot hardware via the network interface and invoke SLAM processing.
**How it works:** The repository contains CMake-based C++ build system that links against Unitree's precompiled robot libraries (libunitree_robotics.so for x86_64 and ARM architectures) and presumably a SLAM library component. Build output is a demo executable (demo_h1) that connects to a robot via specified Ethernet interface and runs SLAM. Dependencies include the unitree_robotics library bundle; exact SLAM algorithm implementation is not detailed in the README excerpt.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go1, Go2, A1, B1, B2) and humanoids (H1, G1) with integrated perception and control stacks. This example extends H1 humanoid capability by wrapping SLAM as an Ethernet-accessible interface aligned with Unitree's standard robot communication patterns.
**Western equivalent:** ROS 2 Navigation2 stack (Open Robotics), Isaac SDK, Clearpath Robotics Boxer SDK
**Maturity:** Active (★ 2, 3 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_slam
---
