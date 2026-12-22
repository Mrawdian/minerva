---
## unitreerobotics/televuer
**Type:** Library
**Domain:** Robotics
**Relevance score:** 74/100
**Problem solved:** Enable immersive teleoperation of Unitree quadruped and humanoid robots using XR devices (Apple Vision Pro, Meta Quest 3, Pico 4) with hand and controller tracking, integrating vision streaming and motion state feedback into a single XR interface.
**How it works:** TeleVuer wraps the Vuer library (a web-based XR visualization framework) to handle Unitree robot teleoperation. It supports multiple display modes (immersive, pass-through, ego) for first-person or augmented reality views, streams robot camera feed via ZMQ or WebRTC, receives hand/controller pose and state from the XR device, and exchanges motion commands with the robot over Unitree's protocol. Written in Python with dependencies on Vuer, OpenSSL for certificate generation, and optional WebRTC libraries. Targets XR platforms with web-based interfaces rather than specific MCU/SoC hardware.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go1, Go2, B1, B2) and humanoids (H1, G1) that use DDS-based communication (via unitree_sdk2) or legacy UDP-based stacks; TeleVuer integrates seamlessly with Unitree's robot control stack to enable XR teleoperation of these platforms.
**Western equivalent:** Spot SDK (Boston Dynamics), Robot Operating System 2 / rclpy (Open Robotics), Isaac Sim (NVIDIA) — though no single Western library directly parallels TeleVuer's XR-first teleoperation abstraction for a specific vendor's robots.
**Maturity:** Experimental (★ 53, 51 forks, updated 2026-05)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/televuer
---
