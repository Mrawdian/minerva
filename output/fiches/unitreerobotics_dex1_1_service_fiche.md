---
## unitreerobotics/dex1_1_service
**Type:** Driver
**Domain:** Robotics
**Relevance score:** 57/100
**Problem solved:** Expose serial communication with the Unitree Dex1-1 parallel gripper (dual M4010 motors) over DDS topics for integration into robot applications. Provides calibration, state feedback, and command interfaces matching the Unitree SDK2 ecosystem.
**How it works:** A serial-to-DDS bridge service written in C++ that communicates with two M4010 motors (motor IDs 0 and 1, controlling right and left fingers) via libserialport over serial port. Publishes gripper state and accepts motion commands via CycloneDDS topics (rt/dex1/right/cmd, rt/dex1/left/cmd, etc.). Includes calibration utility and systemd autostart setup. Supports both arm64 (NVIDIA Jetson Orin NX) and amd64 (x86_64) with precompiled libserialport dependency packages.
**Chinese specificity:** Unitree Robotics (Hangzhou) is the developer of the Dex1-1 gripper and the M4010 motor it drives. This service integrates the gripper into Unitree's unitree_sdk2, which uses CycloneDDS for robot control communication.
**Western equivalent:** ROS2 hardware interface driver (Open Robotics), Universal Robots gripper interface (Universal Robots)
**Maturity:** Active (★ 25, 9 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/dex1_1_service
---
