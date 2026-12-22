---
## unitreerobotics/unilidar_sdk2
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Provide a unified C++ SDK and ROS/ROS2 integration packages to acquire point cloud and IMU data from the Unitree L2 LiDAR, including configuration parameter access via UDP and serial interfaces.
**How it works:** The SDK comprises three main layers: a core C++ library (unitree_lidar_sdk) communicating with the LiDAR over UDP or serial port to retrieve raw point cloud and IMU measurements; a ROS1 package (unitree_lidar_ros) that wraps the SDK and publishes PointCloud2 and IMU topics; and a ROS2 package (unitree_lidar_ros2) with equivalent functionality for ROS2 environments. The LiDAR reports a 192° field-of-view, switchable to 180°, with configurable working modes via bit-mapped control parameters. No specific processor architecture is disclosed; communication is protocol-agnostic (UDP/serial abstraction).
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures the L2 LiDAR as a sensor module for its own quadrupeds (Go2, B2) and humanoids (H1, G1). The SDK is provided open-source alongside Unitree's other robotic middleware, enabling integration into Unitree robot stacks that use unitree_sdk2 (DDS-based) or the older unitree_legged_sdk (UDP-based).
**Western equivalent:** ROS sensor drivers and vendor LiDAR SDKs (e.g. Velodyne Lidar ROS drivers (Velodyne), SICK LiDAR ROS packages (SICK), Ouster SDK (Ouster)), ros_core (Open Robotics)
**Maturity:** Experimental (★ 112, 65 forks, updated 2025-03)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unilidar_sdk2
---
