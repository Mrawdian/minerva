---
## unitreerobotics/dfx_inspire_service
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Provides a C++ controller interface for Unitree's RH56 dexterous hand (made by Inspire Robots) over serial communication, abstracting motor command/state messaging via DDS topics compatible with Unitree H1 and G1 humanoids.
**How it works:** The service communicates with the RH56 hand over USB serial port, translating user commands from DDS topic `rt/inspire/cmd` (MotorCmds_ messages) into low-level motor control and publishing state feedback via `rt/inspire/state` (MotorStates_ messages). Built in C++ using CycloneDDS for messaging, Boost and spdlog for logging. Supports Unitree H1 and G1 humanoid platforms; hand firmware is controlled via serial protocol with 12 motors (both hands combined). Requires unitree_sdk2 (which includes CycloneDDS bindings) as a build dependency.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures H1 and G1 humanoids and integrates the RH56 dexterous hands (a third-party component from Inspire Robots) into their platform; this controller bridges Unitree's DDS-based SDK ecosystem to the hand hardware.
**Western equivalent:** ROS 2 hand control stack (Open Robotics), NVIDIA Isaac SDK for robotic manipulation (NVIDIA)
**Maturity:** Experimental (★ 57, 23 forks, updated 2025-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/dfx_inspire_service
---
