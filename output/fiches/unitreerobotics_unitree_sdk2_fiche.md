---
## unitreerobotics/unitree_sdk2 [UPDATED]
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified control and communication interface for Unitree's current-generation quadruped and humanoid robots (Go2, B2, H1, G1) using DDS middleware, replacing the UDP-based legged_sdk used in older platforms.
**How it works:** The SDK is distributed as prebuilt static libraries (x86_64 and aarch64) with CMake-based example builds and installation scripts. It wraps CycloneDDS 0.10.2 (prebuilt in thirdparty/) as the communication backbone between host controllers and robots. Examples are written in C++ and compiled with GCC 9.4.0 on Ubuntu 20.04 LTS; the project requires CMake ≥3.10, Eigen3, Boost, libyaml-cpp, and libfmt as runtime dependencies. Targets are aarch64 (on-robot compute) and x86_64 (remote controllers).
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures a portfolio of legged robots (Go2, B2, A1, Go1, B1 quadrupeds and H1, G1 humanoids) and dexterous end-effectors; this SDK is their current standard programming interface for Go2, B2, H1, and G1 platforms.
**Western equivalent:** Spot SDK (Boston Dynamics)
**Maturity:** Stable (★ 1502, 409 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2
---
