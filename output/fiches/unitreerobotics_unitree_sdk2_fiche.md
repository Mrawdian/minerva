---
## unitreerobotics/unitree_sdk2
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 66/100
**Problem solved:** Provides a C++ SDK for communicating with Unitree quadruped robots (Go1, Go2, B1, H1 series) across heterogeneous hardware (aarch64 and x86_64), abstracting low-level locomotion control, state telemetry, and sensor fusion interfaces.
**How it works:** Written in C++ with CMake-based build system targeting Ubuntu 20.04 LTS (GCC 9.4.0). Core dependencies include Eigen3 (linear algebra), libyaml-cpp (configuration), Boost (utilities), and libfmt (string formatting). Provides header-only and compiled library interfaces for robot motion commands, IMU/joint state feedback, and wireless communication protocols. Examples demonstrate integration via CMake find_package() pattern.
**Chinese specificity:** Developed by Unitree Robotics, a Chinese quadruped robotics company. SDK targets proprietary Unitree robots (Go1, Go2, B1, H1) which use custom motion controllers; no direct chipset vendor (HiSilicon, Rockchip, Espressif) dependency documented. No WeChat/Alipay/Baidu Cloud integration noted.
**Western equivalent:** Boston Dynamics Spot SDK, ANYmal API (ANYbotics), Clearpath Robotics middleware stack — domain-specific robot motion libraries rather than general-purpose equivalents.
**Maturity:** Stable (★ 1501, 409 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2
---
