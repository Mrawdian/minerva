---
## unitreerobotics/Unitree-Motor-Assistant
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 59/100
**Problem solved:** Provide a Windows desktop debugging and configuration tool for Unitree motor controllers (J288, S288, IM6014). Allows users to test motor parameters, monitor real-time telemetry, and configure firmware without integrating into a full robot system.
**How it works:** Qt 6.6.3–based desktop application (GUI) that communicates with Unitree motors over serial or CAN/USB protocols. Dynamically links to Qt libraries under LGPLv3; the application code itself is BSD 3-Clause licensed. No robotics framework dependency mentioned; targets Windows only. Source code for Qt dependencies (qtbase, qtserialport) is provided via official upstream.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1) and their associated actuators; this tool is a companion debugging utility for Unitree's proprietary motor controllers used in those platforms.
**Western equivalent:** None — a closed-loop servo motor tuning GUI is vendor-specific; Western robot makers (Boston Dynamics, Clearpath) do not publish equivalent standalone motor calibration tools.
**Maturity:** Active (★ 2, 3 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/Unitree-Motor-Assistant
---
