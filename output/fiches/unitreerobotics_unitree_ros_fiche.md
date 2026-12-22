---
## unitreerobotics/unitree_ros
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 70/100
**Problem solved:** Provides ROS simulation and control interfaces for Unitree quadruped, humanoid, and manipulator robots in Gazebo, enabling low-level joint control (torque, position, velocity) across a diverse portfolio of robot morphologies without requiring access to real hardware.
**How it works:** The repository contains URDF/SDF robot descriptions and launch files for 30+ Unitree robot models organized under `robots/` directory. Each model defines kinematics (DOF counts range from 6 to 75 depending on configuration), joint controllers, and Gazebo simulation parameters. It integrates with ROS via standard joint controllers; it is complementary to `unitree_ros_to_real` for controlling actual robots over DDS (CycloneDDS on newer units) or UDP (older Go1/A1/B1). Written in Python and XML (URDF), it has no specific CPU/RTOS constraints as it runs on any ROS-capable host (typically Linux on x86-64 or ARM).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the robot platforms (Go1, Go2, A1, B1, B2, H1, G1, Z1, etc.) whose models and control interfaces this repository provides; the repository is the official ROS integration layer for the Unitree ecosystem.
**Western equivalent:** Boston Dynamics SDK, ANYmal ROS packages (ANYbotics), HyQ simulation packages (IIT)
**Maturity:** Stable (★ 1678, 470 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros
---
