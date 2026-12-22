---
## unitreerobotics/unitree_sdk2_rs
**Type:** Library
**Domain:** Embedded
**Relevance score:** 51/100
**Problem solved:** Provide Rust bindings to the Unitree SDK2 C++ library, enabling Rust-native code on Unitree quadruped robots to publish/subscribe to DDS topics and invoke RPC procedures using the same message types and wire format as the official C++ SDK.
**How it works:** The crate wraps the official unitree_sdk2 C++ SDK via a cxx FFI bridge, exposing generated Rust types from msgs/*.msg files, Publisher and Subscriber templates for DDS pub/sub, and rpc::RpcClient/rpc::RpcServer for synchronous RPC. It reuses the C++ SDK's prebuilt libraries and CDR serialization, so Rust code interoperates directly with C++ programs on the robot. Build configuration supports local SDK path or GitHub fetch via environment variables (UNITREE_SDK2_PATH, UNITREE_SDK2_URL).
**Chinese specificity:** Unitree Robotics is a Chinese quadruped robotics manufacturer; this SDK is their official integration layer. No tie to a specific Chinese chipset vendor, compliance standard, or cloud platform is evident from the README.
**Western equivalent:** ROS2 Rust bindings (via rcl), Paho MQTT Rust client (for pub/sub patterns)
**Maturity:** Active (★ 6, 2 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_sdk2_rs
---
