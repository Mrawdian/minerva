---
## unitreerobotics/dfx_inspire_service
**Type:** Library
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Provides a C++ controller interface for Unitree's RH56 dexterous hand (made by Inspire Robots), enabling joint-level motor command and state telemetry over serial/DDS communication for integration with Unitree H1 and G1 humanoids.
**How it works:** The controller runs as a service that communicates over serial (RS-232/USB) with the hand's microcontroller and exposes a DDS topic interface (`rt/inspire/cmd` for commands, `rt/inspire/state` for state feedback). Written in C++, it depends on libboost, libspdlog, and unitree_sdk2 (which provides DDS/CycloneDDS bindings and the MotorCmds_/MotorStates_ message types). The example application demonstrates commanding 12 motors (both hands) via IDL arrays. Builds with CMake on Linux (ARM64 or x86 as host); runs on H1/G1 robots.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures the H1 and G1 humanoid robots that use this hand controller. The RH56 hand itself is made by Inspire Robots (a separate company), but Unitree integrates it into their humanoid platform via the unitree_sdk2 DDS middleware.
**Western equivalent:** Shadow Hand's motor command API, Universal Robots gripper SDK (Universal Robots)
**Maturity:** Experimental (★ 57, 23 forks, updated 2025-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/dfx_inspire_service
---
