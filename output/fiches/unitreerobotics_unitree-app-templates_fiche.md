---
## unitreerobotics/unitree-app-templates
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 45/100
**Problem solved:** Provides template applications and Docker packaging guidelines for developers to deploy custom software on Unitree robots (G1, Go2, B2, etc.) through the Unitree App Store, abstracting deployment complexity behind a standardized HTTP-service interface.
**How it works:** Monorepo structure with example projects (G1 Mimic Learning Demo in C++ and Python) that implement robot control policies; applications are containerized using Docker and must expose an HTTP service on port 80 with metadata defined in YAML. The G1 demo demonstrates mimic learning for humanoid robot control using policies trained offline.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) develops quadruped (Go2, B2) and humanoid (G1, H1) robots that communicate via unitree_sdk2 over DDS; this template repository enables third-party developers to build and deploy applications for Unitree's proprietary robot ecosystem.
**Western equivalent:** Boston Dynamics SDK (Boston Dynamics), ROS 2 navigation stack (Open Robotics), MoveIt (PickNik Robotics)
**Maturity:** Experimental (★ 22, 8 forks, updated 2026-06)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree-app-templates
---
