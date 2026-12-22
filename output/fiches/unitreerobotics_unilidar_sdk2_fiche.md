---
## unitreerobotics/unilidar_sdk2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified interface to acquire point-cloud and IMU data from the Unitree L2 LiDAR, and to configure its operating parameters (field-of-view mode, ranging distance, scan frequency). The SDK includes native C++ bindings plus ROS1 and ROS2 integration packages.
**How it works:** The SDK is split into three layers: (1) unitree_lidar_sdk, a C++ library that handles UDP communication with the L2 hardware and exposes point-cloud/IMU getters and configuration setters; (2) unitree_lidar_ros and unitree_lidar_ros2, which wrap the C++ layer into ROS sensor_msgs publishers. Build uses CMake. The hardware target is the Unitree L2 LiDAR (a 2D scanning LiDAR, not specified to any particular CPU arch in the README).
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures legged robots and their own LiDAR sensors; this SDK is the official driver for the Unitree L2 LiDAR, sold as a product within Unitree's robotics ecosystem and commonly paired with Unitree quadrupeds and humanoids.
**Western equivalent:** ROS sensor_msgs / ROS2 sensor_msgs ecosystem (Open Robotics), Velodyne LAS driver, SICK LMS5xx ROS driver
**Maturity:** Experimental (★ 112, 65 forks, updated 2025-03)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unilidar_sdk2
---
