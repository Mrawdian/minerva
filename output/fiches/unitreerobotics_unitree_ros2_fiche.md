---
## unitreerobotics/unitree_ros2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Enable ROS2-native communication with Unitree quadruped and humanoid robots (Go2, B2, H1) by leveraging CycloneDDS middleware compatibility, eliminating the need to wrap the lower-level Unitree SDK2 interfaces for each ROS2 application.
**How it works:** The repository provides ROS2 message definitions and example applications that communicate directly with Unitree robots via CycloneDDS, the same DDS middleware used by ROS2. It includes two workspaces: cyclonedds_ws (containing unitree_go and unitree_api ROS2 packages with message definitions) and example (containing control examples). Supported on Ubuntu 20.04 (ROS2 Foxy) and Ubuntu 22.04 (ROS2 Humble); requires CycloneDDS 0.10.2, rmw-cyclonedds-cpp, and libyaml-cpp-dev. The robots themselves run on Unitree's proprietary stack but expose a DDS interface.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Go2, B2, and H1 robots, all of which natively communicate via CycloneDDS and are programmed through Unitree SDK2. This ROS2 wrapper directly targets Unitree's own robot platform and hardware without intermediate translation layers.
**Western equivalent:** Boston Dynamics Spot ROS2 driver (Boston Dynamics), Clearpath Ridgeback ROS2 stack (Clearpath), ANYmal ROS2 integration (ANYbotics)
**Maturity:** Stable (★ 915, 268 forks, updated 2026-07)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_ros2
---
