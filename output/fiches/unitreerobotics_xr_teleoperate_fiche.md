---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable remote teleoperation of Unitree humanoid robots (H1, H1.2, H2, R1) from XR headsets (Apple Vision Pro, Meta Quest, PICO) by translating spatial input from extended reality controllers into robot joint commands via a Linux PC relay.
**How it works:** Python-based architecture with three main components: (1) televuer—WebRTC/HTTPS server for secure XR device connection; (2) teleimager—video streaming module using PyTurboJPEG and ZMQ for low-latency camera feed; (3) unitree_sdk2_python—Robot SDK for communicating with Unitree robots over network. Deployment requires Ubuntu 20.04+, conda environment, Pinocchio 3.1.0 for kinematics, and optional Isaac Lab simulation integration. BrainCo hand controller input is supported as of v1.6.
**Chinese specificity:** Hosted on GitHub by unitreerobotics (Unitree Robotics is a Chinese robotics company based in Hangzhou); no particular technical tie to Chinese chipset vendors or standards beyond the publisher's geographic origin.
**Western equivalent:** OpenTeleVision (reference implementation for teleoperation), ROS 2 + MoveIt (alternative motion planning stack), Gazebo simulation pipeline
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
