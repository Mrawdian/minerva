---
## unitreerobotics/unitree_ros2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Expose Unitree quadruped and humanoid robots (Go2, B2, H1) to ROS2 developers by wrapping the proprietary Unitree SDK2 (which uses CycloneDDS) into ROS2 message types, eliminating the need to learn the vendor SDK.
**How it works:** The repository provides ROS2 packages that layer on top of Unitree SDK2 and CycloneDDS. It includes message definitions for Go2, B2, and H1 robots in cyclonedds_ws/unitree/unitree_go and cyclonedds_ws/unitree/unitree_api, plus example applications in a separate workspace. The code is built with colcon (ROS2 build system) and tested on Ubuntu 20.04 (ROS2 Foxy) and Ubuntu 22.04 (ROS2 Humble); compilation requires libyaml-cpp-dev, rmw-cyclonedds-cpp, and rosidl-generator-dds-idl. Developers can also use Docker or VS Code Dev Containers for the development environment.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Go2 and B2 quadrupeds and H1 humanoid, all of which use CycloneDDS-based communication in Unitree SDK2; this ROS2 adapter bridges those robots to the ROS2 middleware ecosystem.
**Western equivalent:** Boston Dynamics Spot SDK, ANYmal ROS2 integration, Clearpath Warthog/Husky ROS drivers
**Maturity:** Stable (★ 915, 268 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros2
---
