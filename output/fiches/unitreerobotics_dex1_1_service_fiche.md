---
## unitreerobotics/dex1_1_service
**Type:** Driver
**Domain:** Robotics
**Relevance score:** 57/100
**Problem solved:** Expose serial command/state communication with Unitree's Dex1-1 parallel-jaw gripper (dual M4010 motors) over DDS middleware, enabling integration into robotics applications that use Unitree's SDK2 architecture.
**How it works:** A C++ serial-to-DDS bridge daemon (dex1_1_gripper_server) that connects to two M4010 motor controllers (motor IDs 0 and 1 for right and left grippers) via libserialport and publishes/subscribes to CycloneDDS topics (rt/dex1/right/cmd, rt/dex1/right/state, rt/dex1/left/cmd, rt/dex1/left/state). Includes calibration tooling and systemd autostart configuration. Pre-built libserialport0 and libserialport-dev packages are bundled for arm64 (NVIDIA Jetson Orin NX) and amd64 (x86_64).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs the Dex1-1 gripper and M4010 actuator; this service integrates the gripper into Unitree's DDS-based SDK2 ecosystem used by their Go2, B2, H1, and G1 robot platforms.
**Western equivalent:** Robotiq ROS driver, Universal Robots ROS driver (Universal Robots), Schunk gripper driver stack
**Maturity:** Active (★ 25, 9 forks, updated 2026-09)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/dex1_1_service
---
