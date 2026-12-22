---
## unitreerobotics/UniArmL1
**Type:** Framework
**Domain:** Robotics
**Relevance score:** 74/100
**Problem solved:** Provide a lightweight 6-DOF robot arm teleoperation framework with standardized data collection for imitation learning; bridge real-world arm demonstrations to training pipelines via unified data formats compatible with LeRobot.
**How it works:** Python-based teleoperation system supporting three input modes (VR controller via XRoboToolkit, keyboard, leader–follower arm pairs) communicating over serial/USB with the UniArmL1 arm. Fixed-frequency data recording captures joint angles and camera images; outputs datasets in a format directly compatible with the companion unitree_lerobot repository for imitation learning. Visualization uses Meshcat; arm kinematics handled via URDF and MeshCat geometry.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadrupeds, humanoids, and robotic arms; this project is the official teleoperation and data-collection framework for the UniArmL1 arm, designed to integrate with Unitree's own imitation-learning fork (unitree_lerobot).
**Western equivalent:** ALOHA / Mobile ALOHA (Stanford)
**Maturity:** Active (★ 39, 8 forks, updated 2026-08)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/UniArmL1
---
