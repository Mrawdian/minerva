---
## unitreerobotics/unitree-app-templates
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 45/100
**Problem solved:** Provides a standardized template and packaging framework for developers to create and deploy applications for Unitree robots (G1, etc.) through a Docker-based app store infrastructure. Demonstrates integration of imitation learning policies with robot control APIs.
**How it works:** The repository contains example projects (C++ controller + Python service) that communicate with Unitree robots via the unitree_sdk2 library over DDS middleware (CycloneDDS). Applications are containerized using Docker with metadata.yaml configuration; the entry point must expose an HTTP service on port 80. The G1 Mimic Learning Demo showcases policy-based control by running a Python command server that interfaces with the robot SDK.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1). This repository provides the official application template framework for Unitree's proprietary App Store ecosystem, targeting their robots which communicate via unitree_sdk2 and DDS-based protocols.
**Western equivalent:** Boston Dynamics SDK (Boston Dynamics), Spot SDK (Boston Dynamics), ANYmal Robot Software Stack (ANYbotics)
**Maturity:** Experimental (★ 22, 8 forks, updated 2026-06)
**Language:** English
**GitHub:** https://github.com/unitreerobotics/unitree-app-templates
---
