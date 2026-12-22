---
## unitreerobotics/D2-Arm
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provide a Python SDK and ROS integration for controlling the D2 robotic arm, alongside a web-based control interface (ArmEcho) that abstracts UDP and USB serial communication protocols.
**How it works:** The package comprises four components: (1) ArmEcho, a containerized web UI (x86_64 and aarch64 Docker images, accessed via port 8000) that configures and monitors the arm; (2) a Python SDK distributed as manylinux2014 wheels (cp310-abi3 ABI, Python 3.10–3.12) that wraps motion primitives (joint/Cartesian targets, real-time servo control, payload identification); (3) a standard ROS catkin package (D2_URDF) with URDF model, meshes and launch files for simulation and planning tools; (4) API documentation and 13 example scripts demonstrating connection (UDP 192.168.123.2:2000 or USB serial), enable/disable, motion modes (movej, servoj, teach/playback), gripper control and firmware upgrade. Communication defaults to UDP; USB serial (pyserial) is optional. No chipset details are exposed in the delivery package.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is the maker of the D2 arm; this is an official delivery kit for one of its products. The SDK and ROS model follow standard open-source conventions and do not target Chinese-specific chips, clouds or protocols.
**Western equivalent:** Panda Research Robot SDK, UR+ Ecosystem, KUKA iiQKA SDK
**Maturity:** Active (★ 1, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/D2-Arm
---
