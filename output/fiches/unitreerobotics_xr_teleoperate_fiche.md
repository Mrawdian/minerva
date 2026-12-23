---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable real-time teleoperation of Unitree humanoid robots (H1, G1, H2, R1) from XR headsets (Apple Vision Pro, Meta Quest, PICO) using hand and controller tracking with dexterous hand retargeting.
**How it works:** Python application built on unitree_sdk2_python (DDS/CycloneDDS for robot communication), teleimager submodule (ZeroMQ-based image streaming with optional WebRTC), and televuer submodule (Vuer protocol over HTTPS/WebSocket for XR client connection). Hand retargeting uses dex-retargeting library. Supports XR hand tracking or XR controller input (including walking commands). Tested on Ubuntu 20.04/22.04; supports multiple dexterous hands (Unitree Dex1-1, Dex3-1, BrainCo, Inspire).
**Chinese specificity:** Unitree Robotics (Hangzhou) develops humanoid robots (H1, G1, H2, R1) and dexterous hands (Dex1, Dex3) with integrated actuators and sensors; this repository provides teleoperation firmware for Unitree's proprietary robot platform via its open-source SDK.
**Western equivalent:** None — it builds on OpenTeleVision (UC San Diego) and adapts it to Unitree humanoids
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
