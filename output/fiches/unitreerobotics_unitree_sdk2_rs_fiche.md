---
## unitreerobotics/unitree_sdk2_rs
**Type:** Library
**Domain:** Robotics
**Relevance score:** 51/100
**Problem solved:** Provide Rust language bindings to the Unitree SDK2 C++ library, enabling Rust developers to write control software for Unitree robots (Go2, B2, H1, G1) using the same DDS message types and RPC mechanisms as the official C++ SDK.
**How it works:** The crate wraps unitree_sdk2 (the official C++ SDK) via a cxx bridge to expose Rust APIs for DDS message types, publish/subscribe, and RPC calls. Message types are code-generated from .msg files and use CDR wire format for interoperability with other unitree_sdk2 programs. The build fetches prebuilt unitree_sdk2 libraries; it can use a local SDK path, a custom git URL, or clone from GitHub by default. No feature flags; all functionality is enabled by default.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is a Chinese robotics vendor that manufactures quadrupeds (Go2, B2, A1, Go1, B1) and humanoids (H1, G1) programmed through unitree_sdk2 over DDS. This Rust binding targets Unitree's current-generation robots and maintains wire-format compatibility with their C++ ecosystem.
**Western equivalent:** legged_gym (ETH Zurich) for training (ETH Zurich), Isaac Gym (NVIDIA) for simulation of legged robots; for general robot SDKs: ROS (NVIDIA), Drake (MIT), Webots (Cyberbotics)
**Maturity:** Active (★ 6, 2 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_rs
---
