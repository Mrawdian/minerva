---
## unitreerobotics/unitree-motor-debugging-assistant
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 60/100
**Problem solved:** Provide a Windows desktop GUI for real-time tuning, diagnostics, and firmware management of Unitree GO-M8010-6 motor actuators over serial communication.
**How it works:** Electron-based desktop application (bilingual CN/EN UI) paired with a local backend service (server.exe) running on Windows. The frontend communicates with the backend via HTTP and WebSocket on localhost:26565. Supports real-time telemetry display (motor ID, mode, torque, speed, position, temperature, error state), parameter input (target torque/speed/position, control gains kp/kd, comms frequency), and configuration tools (ID query/modify, firmware update from .bin files, auto-calibration control, error clearing, logging). Logs written to %APPDATA%\unitree-motor-debugging-assistant\logs\.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1) and their own actuators; this tool is a first-party debugging assistant for the GO-M8010-6 motor integrated into Unitree's robot platform.
**Western equivalent:** ROS motor control GUIs (e.g. rqt plugins from Open Robotics), vendor motor tuning tools (e.g. MAXON EPOS Studio, Maxon motor commissioning software)
**Maturity:** Active (★ 5, 1 forks, updated 2026-07)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree-motor-debugging-assistant
---
