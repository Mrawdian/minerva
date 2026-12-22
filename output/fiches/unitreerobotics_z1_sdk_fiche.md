---
## unitreerobotics/z1_sdk
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 60/100
**Problem solved:** Provide a software SDK for controlling the Z1 robotic arm from Unitree, including low-level communication protocols, kinematics, and motion control interfaces for C++ and Python applications.
**How it works:** The Z1 SDK is a framework for communicating with the Z1 arm over a network protocol (likely DDS-based, consistent with Unitree's newer robot architecture). It exposes APIs for joint control, end-effector positioning, and sensor feedback. The SDK is written in C++ with Python bindings. Hardware target is the Z1 arm itself, which runs Unitree's control stack on an embedded Linux-based compute module.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Z1 robotic arm and other legged and humanoid robots; this SDK is Unitree's official control interface, integrating with their proprietary actuator protocols and distributed control architecture used across their robot lineup.
**Western equivalent:** ROS 2 (Open Robotics), Universal Robots+ SDK (Universal Robots), Franka Control Interface (Franka Emika)
**Maturity:** Experimental (★ 48, 43 forks, updated 2025-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/z1_sdk
---
