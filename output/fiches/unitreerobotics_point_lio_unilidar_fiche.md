---
## unitreerobotics/point_lio_unilidar
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Adapt the Point-LIO lidar-inertial odometry algorithm to work with Unitree's L1 and L2 LiDAR sensors for low-speed mobile robots. Provides ROS integration and example launch files for real-time SLAM and mapping.
**How it works:** C++ implementation of Point-LIO wrapped in a ROS node architecture. Depends on Point-LIO (from HKU-MARS), Eigen, PCL, and ROS Noetic. Integrates with Unitree's unilidar_sdk (for L1) and unilidar_sdk2 (for L2) via ROS message passing. The algorithm fuses LiDAR point clouds and IMU data to estimate robot odometry and build occupancy maps. Can run on live sensor data or recorded rosbag datasets. Outputs point cloud maps (.pcd) viewable with pcl_viewer.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures the L1 and L2 LiDAR sensors and provides the proprietary SDKs (unilidar_sdk, unilidar_sdk2) that this code integrates with. The package is designed specifically for Unitree's low-cost, non-repetitive-scanning LiDAR products used on Unitree quadrupeds and other low-speed mobile platforms.
**Western equivalent:** Cartographer, LOAM, LeGO-LOAM
**Maturity:** Experimental (★ 543, 101 forks, updated 2025-06)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/point_lio_unilidar
---
