---
## unitreerobotics/unitree_ros2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Enable ROS2 developers to communicate directly with Unitree quadruped and humanoid robots (Go2, B2, H1) using native ROS2 messages over CycloneDDS, without wrapping the proprietary Unitree SDK2 interface.
**How it works:** The repository wraps Unitree SDK2 (which uses CycloneDDS for robot communication) as a ROS2 middleware package. It provides ROS2 message definitions for Unitree robots in workspaces (cyclonedds_ws/unitree/unitree_go, unitree_api), supports ROS2 distributions foxy and humble on Ubuntu 20.04 and 22.04, and requires compilation of CycloneDDS 0.10.2 and colcon-based build. Code is in C++ and Python; the repository includes Docker development containers and GitHub Actions CI/CD workflows.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go2, B2) and humanoids (H1) that natively communicate via CycloneDDS and Unitree SDK2; this ROS2 adapter allows direct integration with these robots without middleware translation.
**Western equivalent:** Boston Dynamics Spot SDK (Boston Dynamics), Clearpath Ridgeback ROS driver (Clearpath Robotics), ANYmal ROS2 integration (ANYbotics)
**Maturity:** Stable (★ 915, 268 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros2
---
