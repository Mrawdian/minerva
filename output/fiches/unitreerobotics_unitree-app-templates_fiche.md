---
## unitreerobotics/unitree-app-templates
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 45/100
**Problem solved:** Provides template applications and packaging scaffolding for developers to quickly build and deploy applications on the Unitree App Store for Unitree robots (G1, H1, Go2, B2, etc.). Includes a worked example of mimic learning control policies for humanoid locomotion.
**How it works:** Monorepo containing Docker-based application templates with C++ and Python controllers. The g1_mimic_demo uses Python to run a command server interfacing with Unitree's G1 humanoid robot via the unitree_sdk2 (which uses DDS/CycloneDDS for communication). Applications are packaged as Docker containers with metadata.yaml manifests and must expose an HTTP service on port 80. Dependencies include unitree_sdk2 and Python runtime; no on-device inference or Edge AI components are described in the README.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped robots (Go1, Go2, B1, B2, A1) and humanoids (H1, G1). This repository provides templates specifically for Unitree's proprietary App Store ecosystem and demonstrates control of the G1 humanoid.
**Western equivalent:** Boston Dynamics SDK, Clearpath Robotics ROS packages, ANYmal software stack
**Maturity:** Experimental (★ 22, 8 forks, updated 2026-06)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree-app-templates
---
