---
## unitreerobotics/R1-7A
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Enable teleoperation and imitation learning data collection for Unitree's R1-7A robotic arm using VR hand controllers (PICO) with synchronized multi-camera recording and trajectory replay in simulation or real-time.
**How it works:** Python-based teleoperation framework that interfaces PICO XR hand controllers to single or dual R1-7A 7-DOF arms and Dex1 grippers over serial (USB-485 adapters). Records joint targets, motor states, and multi-view camera streams into MCAP format at 90 Hz control rate and 30 Hz observation rate. Supports MuJoCo simulation for trajectory visualization and real-hardware playback without VR hardware. Main entry point is `scripts/teleop.py` with mode flags (--right, --left, --dual, --sim) and optional recording (--record).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is the maker of R1-7A and Dex1 hardware. The framework integrates Unitree's motor control SDK and gripper interface over proprietary serial protocols.
**Western equivalent:** ROS2 MoveIt Commander with Gazebo (Open Robotics), NVIDIA Isaac Sim with Isaac SDK (NVIDIA), Universal Robots URScript with URSim (Universal Robots)
**Maturity:** Active (★ 13, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/R1-7A
---
