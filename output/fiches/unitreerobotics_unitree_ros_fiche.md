---
## unitreerobotics/unitree_ros
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 70/100
**Problem solved:** Provides ROS-based simulation and control interfaces for Unitree quadruped, humanoid, wheeled, and mobile manipulator robots in Gazebo, enabling low-level joint control (torque, position, angular velocity) and integration with high-level control frameworks.
**How it works:** The repository contains URDF/SDF robot description packages organized under robots/ for each Unitree platform (Go1, Go2, A1, B1, B2, H1, G1, Z1 arm, Dex hands, etc.), Gazebo simulation integration via gazebo_ros plugins for joint control, and launch files for spawning models. Written in XML (URDF), Python, and CMake; built on ROS (Noetic/Humble), Gazebo, and the standard gazebo_ros_control stack. Targets x86 Linux for simulation; real robot control uses either unitree_sdk2 (DDS-based for newer robots) or unitree_legged_sdk (UDP-based for older quadrupeds).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures quadruped robots (Go1, Go2, A1, B1, B2), humanoids (H1, G1), the Z1 robotic arm, and dexterous hands; this repository is the open-source simulation layer for their proprietary robot firmware and SDK.
**Western equivalent:** Isaac Lab (NVIDIA), Webots (Cyberbotics), CoppeliaSim (Coppelia Robotics)
**Maturity:** Stable (★ 1678, 470 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros
---
