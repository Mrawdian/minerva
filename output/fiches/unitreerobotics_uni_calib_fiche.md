---
## unitreerobotics/uni_calib [UPDATED]
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Streamline multi-camera calibration (intrinsic, extrinsic, hand-eye) for Unitree humanoid and quadruped robots via a browser-based workbench. Automate board detection, live focus guidance, and one-click deployment of calibration results to the robot's on-board system.
**How it works:** UNICALIB is a browser-based workbench (TypeScript/JavaScript frontend) that captures images from robot cameras, runs OpenCV-based calibration algorithms (intrinsic: Pinhole FOV ≤120° and Fisheye Kannala-Brandt FOV >120°; extrinsic: multi-camera; hand-eye: eye-in-hand and eye-to-hand modes), and validates board geometry (plain chessboard or ChArUco) in real time. It supports live image capture from Unitree robots (G1_D, G1 29-DoF, G1+, R1-A7-D, H2-D) via their kinematic chains defined in URDF files; custom image folders are also accepted. Results (calibration matrices) are copied to the robot via one-click integration.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures humanoid (G1, G1+, H1) and quadruped (Go2, B2) robots; this tool is purpose-built for calibrating the cameras integral to Unitree's robots and their modular arms (Z1) and dexterous hands (Dex1, Dex3).
**Western equivalent:** Kalibr (ETH Zurich) — camera and camera-IMU calibration framework; ROS camera_calibration (Willow Garage / Open Robotics) — single-camera intrinsic calibration; Boston Dynamics' internal tools (not public) — hand-eye calibration for humanoid arms
**Maturity:** Active (★ 9, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/uni_calib
---
