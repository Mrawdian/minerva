---
## unitreerobotics/unitree_ros
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 70/100
**Problem solved:** Provides ROS simulation environments and low-level joint control interfaces (torque, position, velocity) for Unitree quadrupeds, humanoids, arms and dexterous hands in Gazebo, enabling joint-level controller development without access to physical hardware.
**How it works:** The repository contains URDF/SDF robot descriptions organized by morphology (quadrupeds, humanoids, arms, hands) and launch files to spawn models in Gazebo with joint controllers. It is a pure ROS package collection written in XML and Python, with no external inference or compilation requirements. It integrates with standard Gazebo joint interfaces for torque/position/velocity commands. The package provides low-level control only; for high-level locomotion (walking gaits), users must compile against unitree_sdk2 (DDS-based for Go2/B2/H1/G1) or unitree_legged_sdk (UDP-based for older robots like Go1/A1/B1) to control real hardware.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures quadruped robots (Go1, Go2, A1, B1, B2), humanoids (H1, G1), the Z1 robotic arm and dexterous hands. This repository provides simulation models and Gazebo integration for the full Unitree product line, enabling domestic and international developers to prototype control algorithms.
**Western equivalent:** ROS2 control framework, Webots robot simulator, Isaac Sim (NVIDIA)
**Maturity:** Stable (★ 1678, 470 forks, updated 2026-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros
---
