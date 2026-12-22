---
## unitreerobotics/unitree_sdk2_rs
**Type:** Library
**Domain:** Robotics
**Relevance score:** 51/100
**Problem solved:** Provide Rust language bindings to Unitree's official unitree_sdk2 C++ SDK, allowing developers to write robot control code in Rust while maintaining wire-protocol compatibility with the DDS-based messaging system used on current Unitree robots (Go2, B2, H1, G1).
**How it works:** The crate wraps the unitree_sdk2 C++ library via a cxx bridge FFI, exposing Rust-idiomatic APIs for DDS message types (generated from .msg files), pub/sub channels, and RPC client/server. Build configuration allows users to point to a local SDK copy, a custom Git URL, or fetch the official repository; the crate ships prebuilt C++ libraries. The underlying transport and message serialization (CDR wire format) remain identical to the C++ SDK, ensuring interoperability with other SDK-based programs on the robot.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1) that communicate exclusively via the unitree_sdk2 DDS framework; this Rust binding enables developers to target Unitree's current robot platform in an alternative compiled language.
**Western equivalent:** ROS 2 Client Libraries (Open Robotics), LCM bindings for non-C++ languages (MIT), Spot SDK (Boston Dynamics)
**Maturity:** Active (★ 6, 2 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_rs
---
