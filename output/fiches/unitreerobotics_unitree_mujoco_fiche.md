---
## unitreerobotics/unitree_mujoco
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 68/100
**Problem solved:** Provides a MuJoCo-based simulator that exposes the same DDS message interface (LowCmd, LowState, SportModeState, IMUState) as physical Unitree robots, allowing control code written for unitree_sdk2, unitree_sdk2_python, and unitree_ros2 to run unchanged between simulation and hardware without code porting.
**How it works:** The simulator is implemented in two versions: a C++ variant (recommended) built on unitree_sdk2 and MuJoCo, and a Python variant using unitree_sdk2_python and MuJoCo. It includes MJCF robot model files for Go2, B2, H1, G1, and AS2, plus a terrain generation tool. Communication occurs over DDS (CycloneDDS, an open standard), mirroring the real robots' low-level motor control messages (LowCmd for commands, LowState for feedback). Dependencies include libyaml-cpp, libspdlog, Boost, GLFW3, and MuJoCo 3.3.6.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) is a Chinese quadruped and humanoid robot manufacturer. The simulator integrates with Unitree's SDK ecosystem (unitree_sdk2, unitree_sdk2_python, unitree_ros2) and directly simulates Unitree platforms (Go2, B2, H1, G1, AS2).
**Western equivalent:** Isaac Sim (NVIDIA) with NVIDIA's ROS 2 stack (NVIDIA), MuJoCo Python bindings (Google DeepMind) paired with generic robot middleware (Google DeepMind), Gazebo (Open Robotics) with custom robot plugins (Open Robotics)
**Maturity:** Stable (★ 1355, 450 forks, updated 2026-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree_mujoco
---
