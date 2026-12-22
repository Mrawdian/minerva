---
## unitreerobotics/unitree_lerobot
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Enable training and deployment of imitation learning policies for Unitree dual-arm robots (G1, Dex1, Dex3) using the LeRobot framework; convert Unitree proprietary dataset formats to LeRobot v3.0 standard and validate models on physical hardware.
**How it works:** A fork of the HuggingFace LeRobot framework (Python-based imitation learning training stack using PyTorch) integrated with Unitree's SDK for robot communication via DDS. The repository provides: (1) LeRobot training pipeline adapted for Unitree G1 humanoid with dual dexterous hands, (2) dataset conversion tools to map Unitree teleoperation logs to LeRobot v3.0 format, (3) real-robot inference verification module (eval_robot) for model deployment. Supported policies include PI05 and GROOT. Dependencies include PyTorch, transformers (HuggingFace), and unitree_sdk2_python for DDS-based robot control.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures the G1 humanoid and Dex1/Dex3 dexterous hands (actuators and sensors designed in-house); this repository bridges their proprietary teleoperation data formats and robot control APIs to an open-source training framework.
**Western equivalent:** PyBullet with imitation learning modules (NVIDIA/open-source), Dreamer v2 (Google), Mobile ALOHA training stack (Lowe et al./open-source)
**Maturity:** Stable (★ 797, 147 forks, updated 2026-05)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_lerobot
---
