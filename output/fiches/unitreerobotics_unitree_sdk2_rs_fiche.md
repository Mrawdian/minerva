---
## unitreerobotics/unitree_sdk2_rs
**Type:** Library
**Domain:** Robotics
**Relevance score:** 51/100
**Problem solved:** Provide a Rust interface to Unitree's official SDK2 (originally C++) for communicating with current Unitree robots (Go2, B2, H1, G1) via DDS pub/sub and RPC without rewriting bindings or porting the C++ library.
**How it works:** The crate wraps unitree_sdk2 (C++) using the cxx bridge, exposing DDS message types generated from .msg definitions, Publisher/Subscriber APIs, and RpcClient/RpcServer stubs. No build of the C++ SDK is required—prebuilt libraries ship with the crate. Build-time environment variables allow pointing to a local or remote unitree_sdk2 checkout; interoperability with other unitree_sdk2-based programs is preserved through identical CDR wire format and message types. Supported platforms are determined by the upstream unitree_sdk2 (Rust adds an additional layer without restricting hardware targets).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go2, B2) and humanoids (H1, G1) that communicate exclusively via unitree_sdk2 over DDS; this Rust binding enables native Rust development on those platforms.
**Western equivalent:** ROS 2 Client Library for Rust (Open Robotics), Spot SDK (Boston Dynamics)
**Maturity:** Active (★ 6, 2 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_rs
---
