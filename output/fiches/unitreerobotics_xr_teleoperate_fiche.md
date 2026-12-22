---
## unitreerobotics/xr_teleoperate
**Type:** Application
**Domain:** Robotics
**Relevance score:** 78/100
**Problem solved:** Enable remote teleoperation of Unitree humanoid robots (H1, G1, H2, R1) using XR headsets (Apple Vision Pro, Meta Quest, PICO) as an input interface, transmitting operator motion capture and receiving first-person video feedback over network.
**How it works:** Python application built on unitree_sdk2_python (DDS-based communication layer for Unitree robots) and two Unitree submodules: teleimager (video streaming over ZMQ, JPEG-encoded), and televuer (WebRTC/HTTPS front-end for XR clients). Requires pinocchio (kinematics), numpy, and libjpeg-turbo (JPEG decode). Runs on Ubuntu 20.04/22.04; tested with conda environments. Integrates with Isaac Lab for simulation of Unitree robots and dexterous hands (Dex1, Dex3).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures H1, G1, H2, R1 humanoid robots and provides unitree_sdk2_python as open-source; this repository demonstrates teleoperation on Unitree's own humanoid platforms via their DDS-based robotics middleware.
**Western equivalent:** MuJoCo teleoperation examples (Google DeepMind), Spot teleoperation SDK (Boston Dynamics), LeRobot/ALOHA demo code (Hugging Face / Stanford); note that few open-source teleoperation solutions target commercial humanoid robots
**Maturity:** Stable (★ 1763, 372 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/xr_teleoperate
---
