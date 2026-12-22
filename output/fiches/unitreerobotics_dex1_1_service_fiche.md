---
## unitreerobotics/dex1_1_service
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 57/100
**Problem solved:** Provides a serial-to-DDS bridge for the Unitree Dex1-1 parallel gripper (dual M4010 motor configuration), enabling ROS 2 control via standardized DDS topics (rt/dex1/right/cmd, rt/dex1/left/cmd) with motor calibration and automated system startup.
**How it works:** Written in C++ with libserialport for serial communication to the M4010 motors; exposes gripper state/command over DDS middleware; includes calibration utility (dex1_1_gripper_server) for motor ID mapping and zero-point setup; targets arm64 (NVIDIA Jetson Orin NX) and amd64 architectures; bundles offline libserialport0/libserialport-dev .deb packages (v0.1.1) for Ubuntu 22.04 to avoid dependency resolution issues.
**Chinese specificity:** Developed by Unitree Robotics, a Chinese quadruped/gripper robotics manufacturer; the Dex1-1 is a Unitree-designed parallel gripper product line. No integration with Chinese cloud platforms (Baidu, Ali, Tencent) or proprietary Chinese standards detected.
**Western equivalent:** MoveIt 2 gripper controllers, Universal Robots gripper ROS packages
**Maturity:** Active (★ 25, 9 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/dex1_1_service
---
