---
## unitreerobotics/D2-Arm
**Type:** Application
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provides SDK, control software, and ROS integration for Unitree's D2 robotic arm. Specifically addresses the lack of open delivery packages that bundle Python SDK (with UDP and USB serial support), Docker-based supervision interface (ArmEcho), and URDF models for simulation and motion planning.
**How it works:** The package comprises four main components: (1) ArmEcho — a Docker-containerized web interface (available as x86_64 and ARM64 tar archives) with motion visualization and system configuration over HTTP; (2) Python SDK delivered as `cp310-abi3` wheels for CPython 3.10–3.12 on manylinux2014 (x86_64 and aarch64), supporting both UDP (default: 192.168.123.2:2000) and USB serial (pyserial optional) transports; (3) ROS catkin package `D2_URDF` with URDF, meshes, and launch configs; (4) API documentation and 13 Python example scripts covering enable/disable, joint/Cartesian motion, gripper control, firmware upgrade, teach-and-replay, and expert MIT-style raw control. Mutual exclusion enforced at connection time.
**Chinese specificity:** Hosted on Gitee/GitHub by unitreerobotics; no particular Chinese specificity beyond the author.
**Western equivalent:** MoveIt (Picknik Robotics / ROS ecosystem) for motion planning, Franka Emika's Python SDK for robotic arm control, ABB RobotStudio for arm simulation and offline programming.
**Maturity:** Active (★ 1, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/D2-Arm
---
