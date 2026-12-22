---
## unitreerobotics/D2-Arm
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provide a unified control interface (Python SDK, upper machine Docker container, ROS URDF model) for the Unitree D2 robotic arm, supporting both UDP network and USB serial connectivity with motion primitives, state subscription, gripper control, and firmware upgrade.
**How it works:** The repository delivers four components: (1) ArmEcho upper-machine software as architecture-specific Docker images (x86_64, aarch64) served via HTTP on port 8000 for arm configuration and telemetry; (2) Python SDK as `cp310-abi3` wheels for CPython 3.10–3.12 on manylinux2014 (x86_64 and aarch64), exposing a `connect()` context manager and motion methods (`movej`, `movejp`, `servoj`) over UDP (default 192.168.123.2:2000) or USB serial; (3) ROS catkin package `D2_URDF` with URDF, meshes, and launch configs; (4) API documentation and 13 example scripts covering motion, gripper, firmware upgrade, teach-and-replay, and expert MIT control. Only one client may control the arm at a time.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures robotic arms, quadrupeds, humanoids, and actuators; the D2 is their collaborative robotic arm product. The delivery package targets Ubuntu 22.04 (x86_64/ARM64) as the upper-machine host.
**Western equivalent:** ROS MoveIt (Open Robotics), Universal Robots URScript SDK (Universal Robots), FANUC ROBOGUIDE / CRX Controller SDK (FANUC)
**Maturity:** Active (★ 1, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/D2-Arm
---
