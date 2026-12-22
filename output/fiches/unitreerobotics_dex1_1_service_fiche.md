---
## unitreerobotics/dex1_1_service
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 57/100
**Problem solved:** Provides a serial-to-DDS bridge service for the Unitree Dex1-1 parallel two-finger gripper, enabling control and state feedback of dual M4010 motors over ROS 2 middleware. Abstracts low-level motor communication into DDS topics for multi-arm teleoperation or autonomous grasping systems.
**How it works:** A C++ service that runs on Ubuntu 22.04 (arm64 on NVIDIA Jetson Orin NX, amd64 on x86_64 PCs) and bridges serial communication with the Dex1-1 gripper's M4010 motors to ROS 2 DDS. Each gripper finger (left/right, motor IDs 0/1) exposes command and state topics (rt/dex1/right/cmd, rt/dex1/right/state, etc.). Dependencies include libserialport (for serial I/O) and CycloneDDS (Unitree's standard middleware). The service includes calibration routines and autostart systemd integration.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the Dex1-1 gripper and M4010 actuator; this service integrates the gripper into Unitree's standard ROS 2 ecosystem using CycloneDDS, consistent with their quadruped and humanoid robot SDKs (unitree_sdk2).
**Western equivalent:** MoveIt (PickNik Robotics), Universal Robots+ (URPlus), NVIDIA Isaac SDK (NVIDIA)
**Maturity:** Active (★ 25, 9 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/dex1_1_service
---
