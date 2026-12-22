---
## unitreerobotics/unitree_sdk2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified C++ SDK for communicating with and controlling Unitree quadruped and humanoid robots (Go2, B2, H1, G1, etc.) via DDS, replacing per-robot communication protocols and enabling coordinated multi-robot teleoperation and autonomous behaviors.
**How it works:** The SDK is a C++ library built with CMake targeting Linux (Ubuntu 20.04 LTS) on aarch64 and x86_64 CPUs. It depends on CycloneDDS for middleware, Eigen3 for math, Boost for utilities, libyaml-cpp for configuration, and libfmt for formatting. Applications link against the installed SDK library and instantiate robot objects to send commands and receive state over DDS topics. The examples demonstrate motor control, IMU telemetry, and high-level locomotion APIs.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs quadruped robots (Go2, B2, A1, Go1, B1) and humanoids (H1, G1) with integrated actuators and perception modules. This SDK is their primary interface for autonomous control of current-generation robots.
**Western equivalent:** ROS 2 (Open Robotics), Isaac SDK (NVIDIA), LeRobot framework (Hugging Face)
**Maturity:** Stable (★ 1501, 409 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2
---
