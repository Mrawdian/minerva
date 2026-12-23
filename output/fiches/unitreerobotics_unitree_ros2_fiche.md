---
## unitreerobotics/unitree_ros2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Enable ROS 2 developers to control Unitree quadruped (Go2, B2) and humanoid (H1) robots using standard ROS 2 messages and DDS middleware, without wrapping the proprietary SDK.
**How it works:** The repository provides ROS 2 message packages (unitree_go, unitree_hg, unitree_api) that map directly to Unitree's CycloneDDS protocol. Unitree robots natively communicate via CycloneDDS, and since ROS 2 uses DDS as its underlying middleware, the robot accepts ROS 2 topic messages without intermediate translation. The code is written in C++ and requires CycloneDDS 0.10.2 (or newer for ROS 2 Humble), libyaml-cpp, and standard ROS 2 build tools (colcon). Tested on Ubuntu 20.04 (ROS 2 Foxy) and Ubuntu 22.04 (ROS 2 Humble).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures quadruped (Go2, B2) and humanoid (H1) robots whose firmware natively implements CycloneDDS communication, allowing direct interoperability with ROS 2.
**Western equivalent:** spot_ros2
**Maturity:** Stable (★ 915, 268 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros2
---
