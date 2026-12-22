---
## unitreerobotics/unitree_sdk2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified C++ SDK for Unitree quadruped and humanoid robots (Go2, B2, H1, G1) to handle DDS-based communication, state queries, motion control, and sensor data streaming without exposing low-level protocol details.
**How it works:** The SDK is a C++ library built on CMake (3.10+) with dependencies on libyaml-cpp, Eigen3, Boost, and libfmt. It supports aarch64 and x86_64 Linux (Ubuntu 20.04 LTS). Communication uses CycloneDDS for real-time messaging between the host controller and robot. Applications link against the SDK via CMake's find_package() and invoke control/sensor APIs; examples demonstrate motion commands and state monitoring.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the quadruped robots Go2, B2 and humanoids H1, G1 that this SDK controls. The library abstracts Unitree's DDS-based proprietary robot communication layer.
**Western equivalent:** ROS 2 (Open Robotics), Spot SDK (Boston Dynamics), Clearpath Robotics motion control libraries (Clearpath Robotics)
**Maturity:** Stable (★ 1501, 409 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2
---
