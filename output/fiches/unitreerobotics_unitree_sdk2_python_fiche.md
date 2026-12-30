---
## unitreerobotics/unitree_sdk2_python
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provides Python bindings to Unitree SDK2, enabling high-level and low-level robot control (locomotion, joint torque commands, sensor readout) and wireless controller input over DDS (CycloneDDS) for Unitree quadrupeds and humanoids.
**How it works:** Python 3.8+ wrapper around unitree_sdk2 using CycloneDDS 0.10.2 for inter-process communication. High-level API abstracts sport modes (stand, velocity control, trajectory following); low-level API exposes direct motor control (joint angle/torque setpoints with Kp/Kd gains) and IMU/state telemetry. The high-level motion service (sport_mode) must be switched off from the app before low-level control, to avoid conflicting commands. Examples demonstrate pub/sub messaging, state polling, and gamepad input handling; users configure network interface (Ethernet) name as a CLI argument.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the quadrupeds and humanoids this SDK drives (examples cover Go2, B2, A2, AS2, H1, H2, G1 and R1; the older Go1, A1 and B1 use a different SDK); this repository is the official Python interface for controlling these robots over Ethernet DDS.
**Western equivalent:** Spot SDK (Boston Dynamics)
**Maturity:** Stable (★ 869, 357 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_python
---
