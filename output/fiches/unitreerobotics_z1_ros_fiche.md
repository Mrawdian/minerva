---
## unitreerobotics/z1_ros
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 57/100
**Problem solved:** Provides a ROS driver and hardware interface for the Unitree Z1 robotic arm, enabling integration with MoveIt for motion planning and control via UDP communication.
**How it works:** The package comprises seven ROS packages: z1_bingup for startup, z1_controller for arm control and SDK connection, z1_hw as a MoveIt hardware interface (creates joint_trajectory_controller and gripper action server), z1_moveit_config for MoveIt configuration, z1_rviz for visualization, z1_examples for MoveIt usage examples, and z1_sdk for UDP-based communication examples. Written in C++ and Python for ROS (version not specified in excerpt). Communicates with the Z1 arm over UDP; not compatible with the separate unitreerobotics/z1_sdk or z1_controller repositories.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures the Z1 robotic arm and other legged and humanoid robots; this ROS package is the official driver for Z1 integration with the open-source ROS ecosystem.
**Western equivalent:** Universal Robots ROS driver (Universal Robots), Franka Emika Panda ROS interface
**Maturity:** Experimental (★ 44, 31 forks, updated 2024-12)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/z1_ros
---
