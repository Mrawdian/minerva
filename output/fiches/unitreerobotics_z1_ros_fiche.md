---
## unitreerobotics/z1_ros
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 57/100
**Problem solved:** Provides a ROS 1 driver stack for the Unitree Z1 manipulator arm, enabling integration with MoveIt for motion planning and control via UDP communication to the robot's SDK.
**How it works:** The package collection comprises seven ROS packages: z1_bingup for startup, z1_controller for arm control and SDK communication (UDP-based), z1_hw as a MoveIt hardware interface, z1_moveit_config for MoveIt configuration, z1_rviz for visualization, z1_examples for MoveIt usage examples, and z1_sdk for UDP communication examples. Written in C++ and Python, it depends on ROS, MoveIt, and the Unitree Z1 SDK. Target hardware is the Unitree Z1 arm.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Z1 manipulator arm and designs the communication protocol; this driver enables ROS users to control Unitree's proprietary arm hardware via its UDP-based SDK.
**Western equivalent:** MoveIt 2 with custom hardware interfaces for universal robot arms (PickNik Robotics), Franka Control Interface for the Panda arm (Franka Emika)
**Maturity:** Experimental (★ 44, 31 forks, updated 2024-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/z1_ros
---
