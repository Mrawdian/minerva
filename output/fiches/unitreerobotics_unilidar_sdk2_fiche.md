---
## unitreerobotics/unilidar_sdk2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Acquire point cloud and IMU data from the Unitree L2 LiDAR, configure its parameters, and publish sensor streams to ROS/ROS2 environments. Provides a unified interface across C++ native code, ROS 1, and ROS 2 middleware.
**How it works:** Three-tier SDK: a core C++ library (unitree_lidar_sdk) communicates with the L2 LiDAR over UDP or serial port to retrieve raw point cloud (with per-point azimuth, elevation, distance, intensity) and 6-DOF IMU measurements; ROS 1 and ROS 2 wrapper packages (unitree_lidar_ros and unitree_lidar_ros2) parse the data and publish as standard sensor_msgs/PointCloud2 and sensor_msgs/Imu topics. The LiDAR supports runtime configuration of FOV (standard 180° or wide-angle 192°), rotation speed, and other parameters via bitfield control.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the L2 LiDAR as part of its robotics platform ecosystem, which includes quadrupeds (Go2, B2) and humanoids (H1, G1) that integrate sensor data via the DDS-based unitree_sdk2 framework.
**Western equivalent:** ROS sensor drivers (Open Robotics), Velodyne ROS driver (Velodyne Lidar), Ouster ROS2 driver (Ouster)
**Maturity:** Experimental (★ 112, 65 forks, updated 2025-03)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unilidar_sdk2
---
