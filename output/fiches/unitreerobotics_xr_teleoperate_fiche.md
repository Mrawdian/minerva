---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable remote operation of Unitree humanoid robots (H1, G1, H2, R1) via XR headsets (Apple Vision Pro, Meta Quest, PICO) through hand tracking or controller input, with real-time video streaming and hand retargeting to compatible end-effectors.
**How it works:** Python application built on unitree_sdk2_python (DDS-based communication with Unitree robots over the network), pinocchio for inverse kinematics, dex-retargeting for hand pose mapping to end-effector commands, and two custom submodules: teleimager (JPEG video streaming over ZeroMQ) and televuer (Vuer-based WebSocket/HTTPS/WebRTC link to XR headsets). Supports Ubuntu 20.04+ with conda for environment management; robot communication is hardware-agnostic (DDS standard) but limited to Unitree humanoids and compatible hands (Dex1-1, Dex3-1, BrainCo, Inspire RH56).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) develops the H1, G1, H2, R1 humanoid robots and Dex1/Dex3 dexterous hands that this teleoperation system targets; the project uses Unitree's proprietary teleimager streaming protocol and unitree_sdk2_python DDS stack.
**Western equivalent:** None — it builds on OpenTeleVision (UC San Diego) and adapts it to Unitree humanoids
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
