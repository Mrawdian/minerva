---
## unitreerobotics/unitree_sdk2 [UPDATED]
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified C++ SDK for Unitree quadruped and humanoid robots (Go2, B2, H1, G1) with DDS-based communication, replacing the older UDP-based legged_sdk and enabling cross-platform teleoperation and control.
**How it works:** The SDK is distributed as prebuilt static libraries (x86_64 and aarch64) with CMake-based example build system; it communicates via CycloneDDS (version 0.10.2, bundled), depends on libyaml-cpp, Eigen3, and Boost, and runs on Ubuntu 20.04 LTS. Source code is not included in the repository; installation copies headers and libraries to a system prefix or user-specified directory. Examples demonstrate robot state queries, motion commands, and sensor access over DDS.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped robots (Go2, B2, A1, Go1, B1) and humanoids (H1, G1) for which this SDK is the primary control interface. The company also produces proprietary actuators and LiDARs integrated into these platforms.
**Western equivalent:** Spot SDK (Boston Dynamics)
**Maturity:** Stable (★ 1511, 409 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2
---
