---
## unitreerobotics/unitree_ros [UPDATED]
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 70/100
**Problem solved:** Provides ROS simulation packages and URDF models for Unitree quadruped, humanoid, and manipulator robots in Gazebo, enabling low-level joint control (torque, position, angular velocity) for over 25 robot variants during development before deployment to physical hardware.
**How it works:** The repository contains URDF descriptions and launch files for each Unitree robot model organized under robots/. It integrates with Gazebo simulator via ROS for joint-level control, supporting quadrupeds (A1, Go1, Go2, B1, B2, As2, AlienGo, Laikago), humanoids (H1, G1, R1, H2), mobile manipulators, and dexterous hands with varying DOF counts (12 to 61). Real robot control uses the companion unitree_ros_to_real package and corresponding hardware SDKs (unitree_sdk2 over DDS for newer robots, unitree_legged_sdk over UDP for older ones). Written in C++ and Python within ROS 1 and ROS 2 ecosystems.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures quadruped robots (Go1, Go2, A1, B1, B2), humanoid robots (H1, G1), the Z1 robotic arm, and proprietary actuators; this repository provides simulation and ROS interfaces for Unitree's full product lineup.
**Western equivalent:** Isaac Sim with robot description files (NVIDIA), CoppeliaSim, Webots
**Maturity:** Stable (★ 1680, 472 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros
---
