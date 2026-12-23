---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable remote piloting of Unitree humanoid robots (H1, G1, H2, R1) from XR headsets (Apple Vision Pro, Meta Quest, PICO) using hand and body tracking for natural teleoperation without manual joystick input.
**How it works:** Python application built on unitree_sdk2_python (DDS-based communication with Unitree robots), integrating the OpenTeleVision/TeleVision stack for XR video streaming (via PyTurboJPEG), dex-retargeting for hand pose mapping to dexterous end-effectors (Unitree Dex1/Dex3, BrainCo, Inspire hands), and HTTPS/WebRTC for secure headset connectivity. Runs on Ubuntu 20.04/22.04; uses Pinocchio for kinematics, conda for dependency management (Python 3.10, numpy 1.26.4).
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the target humanoid robots (H1, G1, H2, R1) and dexterous hands (Dex1-1, Dex3-1); this repository provides the reference teleoperation software for Unitree's publicly announced robots, integrating their proprietary hand control protocols.
**Western equivalent:** None — it builds on OpenTeleVision (UC San Diego) and adapts it to Unitree humanoids
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
