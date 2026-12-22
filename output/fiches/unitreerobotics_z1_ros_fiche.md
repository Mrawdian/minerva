---
## unitreerobotics/z1_ros
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 57/100
**Problem solved:** Provides a ROS driver and hardware abstraction layer for the Unitree Z1 robot arm, enabling control via MoveIt motion planning and gripper actuation through UDP communication with the robot's firmware.
**How it works:** The package stack includes: z1_controller (connects to the Z1 SDK over UDP), z1_hw (MoveIt hardware interface exposing joint_trajectory_controller and gripper action server), z1_moveit_config (MoveIt configuration and kinematics), z1_rviz (visualization), and z1_examples (usage examples). Written in C++ (ROS nodes) and Python. Requires ROS (version not specified), MoveIt, and Unitree's Z1 SDK; communicates with the robot via UDP to a Unitree-manufactured arm.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Z1 arm and its actuators; this driver enables integration of that arm into the ROS ecosystem by wrapping Unitree's proprietary UDP-based control protocol.
**Western equivalent:** MoveIt (Picknik Robotics / ROS community), Universal Robots URCap ecosystem (Universal Robots), abb-ros (ABB)
**Maturity:** Experimental (★ 44, 31 forks, updated 2024-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/z1_ros
---
