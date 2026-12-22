---
## unitreerobotics/unitree_actuator_sdk
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provides a C++ and Python SDK for communicating with and commanding Unitree actuators (GO-M8010-6, A1, B1 motors) over serial protocol. Abstracts motor control structures, gear-ratio conversions, and FOC mode parameters to simplify integration into robot applications.
**How it works:** The SDK offers a serial communication layer (sendRecv) for bidirectional motor command and telemetry exchange. Motor types and control modes are enumerated; examples demonstrate rotor-side vs. output-side coordinate frame conversions and PD gain scaling by gear ratio. Built with CMake; supports x86 (gcc ≥5.4.0) and ARM (gcc ≥7.5.0) platforms. Includes C++ and Python bindings for the command/data structures.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (Go1, Go2, A1, B1, B2, H1, G1) and their own actuator line; this SDK controls Unitree-branded motors integrated into these platforms.
**Western equivalent:** Boston Dynamics SDK (Boston Dynamics), Ghost Robotics SDK (Ghost Robotics), Open Robotics ROS (Open Robotics)
**Maturity:** Experimental (★ 153, 48 forks, updated 2025-01)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_actuator_sdk
---
