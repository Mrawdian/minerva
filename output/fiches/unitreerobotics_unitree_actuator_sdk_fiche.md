---
## unitreerobotics/unitree_actuator_sdk
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provides a C++ and Python SDK for direct serial communication and control of Unitree's GO-M8010-6, A1, and B1 motors over UART/USB, with examples for position/velocity/torque commands and rotor-to-output side coordinate transformations.
**How it works:** The SDK is a lightweight serial driver library written in C++ (with Python bindings) that encapsulates motor command and feedback structures, handles CRC-based frame serialization, and abstracts the protocol for A1/B1 quadruped actuators. It requires gcc 5.4+ (x86) or 7.5+ (ARM), builds via CMake, and runs on Linux. Examples demonstrate FOC mode control with stiffness/damping parameters (kp, kd) and velocity commands, accounting for the internal gear reduction factor between rotor and output shafts.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (Go1, Go2, A1, B1, B2, H1, G1) and their own brushless actuators; this SDK targets Unitree's proprietary motor interfaces and is part of the company's open-source robotics software ecosystem.
**Western equivalent:** ROS motor controller packages (Open Robotics), PR2 gripper/arm driver (Willow Garage), Boston Dynamics Spot SDK (Boston Dynamics)—though the latter is proprietary and black-box; more directly comparable are open motor driver libraries like ODrive (ODrive Robotics), VESC (Benjamin Vedder)
**Maturity:** Experimental (★ 153, 48 forks, updated 2025-01)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_actuator_sdk
---
