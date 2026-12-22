---
## unitreerobotics/unitree_sdk2_python
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 66/100
**Problem solved:** Provides a Python binding for Unitree SDK2, enabling high-level and low-level motor control, state telemetry, and sensor access on Unitree quadruped robots (e.g., Go1, Go2) without requiring C++ development.
**How it works:** Python 3.8+ wrapper around Unitree SDK2 using Eclipse CycloneDDS (0.10.2) as the middleware for DDS-based inter-process communication. Exposes high-level APIs (stand, walk, attitude control, trajectory tracking) and low-level motor commands (joint PD control with configurable kp/kd gains). Dependencies include numpy and opencv-python. Network communication occurs over Ethernet to the robot via the specified interface name (e.g., enp2s0).
**Chinese specificity:** Hosted on GitHub by unitreerobotics (Unitree Robotics, a Chinese quadruped robotics vendor). No particular Chinese chipset, standard, or ecosystem tie beyond the author's geographic origin.
**Western equivalent:** ROS2 Python client libraries, Boston Dynamics Spot SDK (Python), Ghost Robotics SDK
**Maturity:** Stable (★ 869, 357 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_python
---
