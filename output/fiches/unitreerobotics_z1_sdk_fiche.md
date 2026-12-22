---
## unitreerobotics/z1_sdk
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 60/100
**Problem solved:** Provides C++ and Python APIs to control the Z1 robotic arm (Unitree's collaborative arm), handling kinematics, trajectory planning, inverse kinematics, and real-time motion control via UDP communication with the arm's onboard controller.
**How it works:** The SDK exposes C++ classes for arm control (position, velocity, torque modes), inverse kinematics solvers, and trajectory generation. Python bindings are provided via ctypes wrapping of the C++ library. Communication uses UDP to the Z1 arm's controller. The codebase includes examples for pick-and-place, teleoperation, and motion planning. No specific MCU/SoC or RTOS is named in the README; the SDK targets the host controller communicating with the arm.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) designs and manufactures the Z1 arm and its actuators; this SDK is their official control interface for the Z1 arm product line.
**Western equivalent:** MoveIt (PickNik Robotics), Universal Robots SDK (Universal Robots), Staubli VAL3 SDK (Stäubli)
**Maturity:** Experimental (★ 48, 43 forks, updated 2025-09)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/z1_sdk
---
