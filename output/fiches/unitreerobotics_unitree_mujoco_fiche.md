---
## unitreerobotics/unitree_mujoco
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Enable seamless integration of Unitree SDK2 control programs (C++ and Python variants) into a MuJoCo-based simulator for sim-to-real verification of motor controllers, without rewriting application code.
**How it works:** The simulator wraps Unitree SDK2 and SDK2-Python to intercept low-level motor commands (LowCmd, LowState) and IMU data, forwarding them to MuJoCo's physics engine. Two parallel implementations exist: C++ (recommended, using Unitree SDK2 DDS interface and MuJoCo C++ API) and Python (using SDK2-Python bindings). Supported robots include Go2, B2, H1, G1, and AS2; each has an MJCF XML model file. Dependencies include libspdlog, Boost, GLFW3, and MuJoCo 3.3.6+.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is the maker of Go2, B2, H1, G1 quadrupeds and humanoids. The simulator directly interfaces with Unitree's proprietary SDK2 DDS messaging protocol and motor control abstraction, making it specific to Unitree's hardware ecosystem.
**Western equivalent:** Isaac Sim with custom robot URDF/MuJoCo plugin (NVIDIA), Gazebo + ros2_control (Open Robotics), Drake (MIT)
**Maturity:** Stable (★ 1352, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
