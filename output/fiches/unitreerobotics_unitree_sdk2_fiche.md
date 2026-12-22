---
## unitreerobotics/unitree_sdk2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified C++ SDK for Unitree's current generation quadruped and humanoid robots (Go2, B2, H1, G1) using DDS-based communication, abstracting hardware control and state queries into a reusable library.
**How it works:** unitree_sdk2 is a C++ library built with CMake that wraps DDS (CycloneDDS) messaging for robot communication. It targets Ubuntu 20.04 on aarch64 and x86_64 CPUs; examples show integration via standard CMake find_package(). Dependencies include libyaml-cpp for configuration, Eigen for linear algebra, and Boost. The library replaces the older UDP-based unitree_legged_sdk used by Go1/A1/B1.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures quadruped robots (Go2, B2) and humanoids (H1, G1), as well as robotic arms (Z1) and proprietary actuators and LiDARs; this SDK controls their current-generation platforms.
**Western equivalent:** ROS 2 (Open Robotics), Spot SDK (Boston Dynamics), Isaac SDK
**Maturity:** Stable (★ 1501, 409 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2
---
