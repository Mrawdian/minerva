---
## unitreerobotics/unitree_actuator_sdk
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 62/100
**Problem solved:** Provide a C++ and Python SDK to command Unitree actuators (GO-M8010-6, A1, B1 motors) over serial communication, abstracting motor control parameters (stiffness, damping, torque) and handling rotor-to-output-side coordinate conversion.
**How it works:** The SDK is a thin serial communication layer written in C++ and Python that wraps motor command/data structures. Users instantiate a serial port, populate a command struct with motor type, PID gains (kp, kd), desired position/velocity/torque, and call sendRecv() to query motor state. The library handles the distinction between rotor-side and output-side control parameters and provides conversion formulas; motor type determines the gear ratio and control mode (FOC). Builds with CMake (gcc ≥5.4 for x86, ≥7.5 for ARM).
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (Go1, Go2, A1, B1, B2, H1, G1) and their integrated actuators; this SDK is the control interface for Unitree's proprietary motor lineup used across the robot platform.
**Western equivalent:** Pico SDK (Raspberry Pi), nRF Connect SDK (Nordic Semiconductor)
**Maturity:** Experimental (★ 153, 48 forks, updated 2025-01)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_actuator_sdk
---
