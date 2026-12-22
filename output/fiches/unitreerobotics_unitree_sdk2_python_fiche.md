---
## unitreerobotics/unitree_sdk2_python
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a Python interface to Unitree SDK2, enabling control and state monitoring of Unitree quadruped and humanoid robots (Go2, B2, H1, G1) over CycloneDDS middleware. Abstracts DDS communication and motor/IMU/sensor APIs for high-level and low-level robot control.
**How it works:** Python 3.8+ wrapper around Unitree SDK2 using CycloneDDS (Eclipse, version 0.10.2) as the underlying publish–subscribe middleware for robot communication. The package provides high-level APIs (locomotion modes: stand, velocity control, attitude control, trajectory tracking) and low-level motor control (joint PD gains, torque output). OpenCV is used for front-camera image acquisition. Installation can link against a pre-compiled CycloneDDS or build from source; examples demonstrate publisher–subscriber patterns, state queries, and motor commands via Ethernet interface.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1) and their own actuators; this SDK is the primary control interface for their current-generation robots, which communicate exclusively via CycloneDDS over Ethernet.
**Western equivalent:** ROS 2 Python client library (Open Robotics), Spot SDK (Boston Dynamics)
**Maturity:** Stable (★ 869, 357 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_python
---
