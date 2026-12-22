---
## unitreerobotics/unitree_lerobot
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 76/100
**Problem solved:** Enable training and deployment of imitation-learning policies on Unitree humanoid and dexterous-hand hardware using the LeRobot framework, with data conversion tools and real-world inference validation for G1 robot with Dex1/Dex3/BrainCo/Inspire1 hands.
**How it works:** A fork of LeRobot (Hugging Face's imitation-learning framework, written in Python) integrated with Unitree's SDK2 (DDS-based) for data collection, conversion, and model deployment. Includes a utils module for Unitree dataset processing, an eval_robot module for real-machine inference, and simulation verification via Isaac Lab. Supports LeRobot policies (pi05, groot) and multiple dexterous-hand backends; relies on PyTorch for training.
**Chinese specificity:** Unitree Robotics (Hangzhou) develops the G1 humanoid and Dex1/Dex3 end-effectors; this repository adapts the upstream LeRobot framework to their hardware via unitree_sdk2_python, which uses DDS/CycloneDDS for robot communication.
**Western equivalent:** PyBullet with imitation-learning examples, Gym-based learning repositories, ALOHA/Mobile ALOHA derivatives
**Maturity:** Stable (★ 797, 147 forks, updated 2026-05)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_lerobot
---
