---
## unitreerobotics/point_lio_unilidar
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Adapt the Point-LIO LiDAR–inertial odometry algorithm to Unitree's L1 and L2 LiDAR sensors for trajectory estimation and mapping in low-speed mobile robots under vibration and aggressive motion.
**How it works:** ROS C++ package that wraps the Point-LIO algorithm for Unitree LiDAR L1 and L2 (360° × 90° FoV, non-repetitive scanning). Requires Ubuntu 20.04, ROS Noetic, Eigen, PCL, and either unilidar_sdk (L1) or unilidar_sdk2 (L2). Launches via roslaunch and outputs point clouds and odometry; tested with rosbag playback and live sensor streaming.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadrupeds (Go2, B2, A1, Go1, B1) and humanoids (H1, G1) equipped with proprietary LiDAR modules L1 and L2; this repository integrates those sensors with the Point-LIO algorithm for odometry on Unitree platforms.
**Western equivalent:** ROS navigation packages with lidar–inertial odometry backends (e.g, LOAM variants in ROS ecosystem, Clearpath Warthog SDK (Clearpath Robotics)), though no direct equivalent combines a specific vendor's LiDAR with ROS-integrated Point-LIO for a given robot platform
**Maturity:** Experimental (★ 543, 101 forks, updated 2025-06)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/point_lio_unilidar
---
