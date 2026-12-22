---
## unitreerobotics/point_lio_unilidar
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Adapt the Point-LIO lidar-inertial odometry algorithm to work with Unitree's L1 and L2 LiDAR sensors for low-speed mobile robots. Provides ROS integration and example launches for SLAM/mapping with Unitree hardware.
**How it works:** C++ implementation of Point-LIO wrapped as ROS nodes; depends on Point-LIO (from HKU-MARS), Eigen, PCL, and either unilidar_sdk (for L1) or unilidar_sdk2 (for L2). Runs on Ubuntu 20.04 with ROS Noetic. Accepts LiDAR point clouds and IMU data, produces odometry and point-cloud maps; includes rosbag playback capability for dataset-based testing.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) develops and sells the L1 and L2 LiDARs targeted by this implementation; the project tightly integrates Unitree's official lidar SDKs and is designed for Unitree's low-speed mobile robots.
**Western equivalent:** ROS2 Nav Stack with Cartographer (Google), Autoware Perception (Tier IV), Clearpath Robotics middleware (Clearpath)
**Maturity:** Experimental (★ 543, 101 forks, updated 2025-06)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/point_lio_unilidar
---
