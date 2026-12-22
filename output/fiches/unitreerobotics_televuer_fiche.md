---
## unitreerobotics/televuer
**Type:** Library
**Domain:** Robotics
**Relevance score:** 74/100
**Problem solved:** Enable teleoperation of Unitree quadruped and humanoid robots from XR headsets (Apple Vision Pro, Meta Quest 3, Pico 4 Ultra) by bridging hand/controller tracking and camera feeds between the VR device and the robot via a WebSocket/WebRTC streaming interface.
**How it works:** TeleVuer is a Python wrapper around the Vuer library (open-source VR UI framework) that exposes hand pose, controller state, and head tracking from XR devices. It supports three display modes (immersive, pass-through, ego) and streams robot camera feed via ZMQ or WebRTC to the headset. The library integrates with the xr_teleoperate framework and works alongside teleimager for image input; it communicates with Unitree robots (Go2, B2, H1, G1) using the standard robot SDKs (unitree_sdk2 over DDS for newer models, unitree_legged_sdk over UDP for older ones).
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped robots (Go2, B2, A1, Go1) and humanoids (H1, G1) for research and commercial deployment in China and internationally; this library is the XR interface layer for teleoperation of those proprietary platforms.
**Western equivalent:** Vuer (Vuer-AI, the upstream project), Isaac Teleop (NVIDIA), ROS 2 Bridge (Open Robotics) — none provide the same XR-to-robot hand-tracking teleoperation abstraction for Western robot platforms (Open Robotics)
**Maturity:** Experimental (★ 53, 51 forks, updated 2026-05)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/televuer
---
