---
## unitreerobotics/unitree_sdk2_python
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a Python interface to Unitree's SDK2 for controlling and monitoring quadrupedal and humanoid robots (Go2, B2, H1, G1) via DDS (CycloneDDS) messaging. Enables high-level motion commands (stand, walk, attitude control, trajectory tracking) and low-level motor control (joint position/torque) over Ethernet.
**How it works:** Python 3.8+ wrapper around unitree_sdk2 using CycloneDDS 0.10.2 as the middleware for robot communication. The SDK exposes high-level control APIs (sport mode, velocity/attitude/trajectory control, special motions) and low-level status/motor interfaces (joint feedback, IMU, battery state, torque commands). Users define custom DDS message types in Python and communicate with Unitree robots via their network interface. OpenCV is included for front-camera streaming.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadrupedal robots (Go2, B2, A1, Go1, B1) and humanoids (H1, G1); this SDK is the official Python bindings for their current generation of robots (Go2, B2, H1, G1) which use the DDS-based unitree_sdk2 protocol stack.
**Western equivalent:** Boston Dynamics SDK (Boston Dynamics), HEBI Robotics Python API (HEBI Robotics)
**Maturity:** Stable (★ 869, 357 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_python
---
