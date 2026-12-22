---
## unitreerobotics/televuer
**Type:** Library
**Domain:** Robotics
**Relevance score:** 74/100
**Problem solved:** Enable immersive teleoperation of Unitree quadrupeds and humanoids via XR headsets (Apple Vision Pro, Meta Quest 3, Pico 4 Ultra) with hand and controller tracking for intuitive robot control in extended reality environments.
**How it works:** TeleVuer is a Python wrapper around the upstream Vuer library, adapted to integrate with Unitree robots. It manages XR device input streams (hand pose, controller state) and renders robot camera feeds (via ZMQ or WebRTC) to the XR headset in three display modes: immersive (first-person robot view), pass-through (real-world video from headset cameras), and ego (hybrid). It works alongside the teleimager library for image transport and coordinates with the xr_teleoperate library for full teleoperation pipelines.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped robots (Go1, Go2, B1, B2) and humanoids (H1, G1) that this library enables to control via XR. TeleVuer translates hand and controller input from consumer XR devices into proprietary Unitree control protocols.
**Western equivalent:** Meta Horizon Workrooms, Immersive Teleoperations framework components in ROS 2, Isaac Manipulator for teleoperation
**Maturity:** Experimental (★ 53, 51 forks, updated 2026-05)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/televuer
---
