---
## unitreerobotics/dfx_inspire_service
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Provides a middleware controller for Unitree's RH56DFX dexterous hand (12-motor per hand) on H1 and G1 humanoid robots, translating high-level motor command messages into serial-based hardware control via the unitree_sdk2 DDS interface.
**How it works:** C++ application built on unitree_sdk2 (which uses CycloneDDS for message passing) and communicates with the dexterous hand over serial (USB/UART). Accepts MotorCmds_ messages on rt/inspire/cmd topic and publishes MotorStates_ status on rt/inspire/state topic. Dependencies: libboost, libspdlog. Supports Unitree H1 and G1 humanoid robots with separate build paths for each platform.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures H1 and G1 humanoid robots that integrate this controller; the hand is part of Unitree's integrated actuator ecosystem and communicates through CycloneDDS, the standard middleware in Unitree's current robot SDK2 architecture.
**Western equivalent:** ROS2 control stack (Open Robotics), MoveIt (PickNik Robotics)
**Maturity:** Experimental (★ 57, 23 forks, updated 2025-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/dfx_inspire_service
---
