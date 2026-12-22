---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable remote teleoperation of Unitree humanoid robots (H1, G1, H2, R1) from XR devices (Apple Vision Pro, Meta Quest 3, PICO 4 Ultra Enterprise) over network, translating head pose and hand controller input into robot joint commands.
**How it works:** Python application built on unitree_sdk2_python (which uses DDS/CycloneDDS for robot communication), pinocchio for inverse kinematics, and two custom submodules: teleimager (video streaming over ZMQ using PyTurboJPEG) and televuer (WebRTC/HTTPS frontend for XR devices). Runs on Ubuntu 20.04/22.04 PC; tested with conda environment pinning pinocchio 3.1.0 and numpy 1.26.4. Integrates BrainCo hand controller input alongside standard XR device tracking.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures the H1, G1, H2 and R1 humanoid robots that this repository teleoperate; the project extends Unitree's proprietary unitree_sdk2_python to XR input streams.
**Western equivalent:** Boston Dynamics Spot SDK (Boston Dynamics), Open Teleoperations Project (OpenTeleVision), Shadow Robot Teleoperation Suite (Shadow Robot Company)
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
