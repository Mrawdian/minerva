---
## unitreerobotics/unitree_sdk2_python
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provides Python bindings to Unitree SDK2, enabling high-level and low-level robot control (locomotion, joint torque commands, sensor readout) and wireless controller input over DDS (CycloneDDS) for Unitree quadrupeds and humanoids.
**How it works:** Python 3.8+ wrapper around unitree_sdk2 using CycloneDDS 0.10.2 for inter-process communication. High-level API abstracts sport modes (stand, velocity control, trajectory following); low-level API exposes direct motor control (joint angle/torque setpoints with Kp/Kd gains) and IMU/state telemetry. Examples demonstrate pub/sub messaging, state polling, and gamepad input handling; users configure network interface (Ethernet) name as a CLI argument.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadrupeds (Go2, B2, A1, Go1, B1) and humanoids (H1, G1) that run on unitree_sdk2; this repository is the official Python interface for controlling these robots over Ethernet DDS.
**Western equivalent:** ROS 2 (Open Robotics), robot_control libraries, Spot SDK (Boston Dynamics)
**Maturity:** Stable (★ 869, 357 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_python
---
