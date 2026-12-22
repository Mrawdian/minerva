---
## unitreerobotics/D2-Arm
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provide a unified control interface and ROS integration for the D2 robotic arm. The SDK abstracts joint motion planning, gripper control, firmware updates, and payload identification into a Python API; ArmEcho is a web-based supervisory interface; the URDF package enables simulation and planning in ROS ecosystems.
**How it works:** The delivery package contains four main components: (1) Python SDK distributed as architecture-specific cp310-abi3 wheels for x86_64 and aarch64 (covering Python 3.10–3.12), communicating via UDP (default) or USB serial; (2) ArmEcho, a web supervisory control application delivered as Docker images (x86_64/aarch64 tar archives) listening on port 8000; (3) URDF model package for ROS (catkin) with meshes and launch files; (4) API documentation and 13 runnable examples (minimal setup, state subscription, gripper control, firmware upgrade, MIT raw control, Cartesian motion, servo control, teach/replay, payload identification, motion modes, TCP reading, error handling). The arm connects to a Linux control host (Ubuntu 22.04 recommended) and supports 7 DOF joint control with parallel gripper.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures this D2 arm as part of its humanoid and quadruped robot ecosystem. The SDK delivery targets standard Linux x86_64/ARM64 hosts without dependency on proprietary Chinese cloud services or chipsets.
**Western equivalent:** MoveIt (Open Robotics), Universal Robots SDK (Universal Robots), Rethink Robotics' Baxter/Sawyer SDK (archived), ABB RobotStudio API (ABB)
**Maturity:** Active (★ 1, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/D2-Arm
---
