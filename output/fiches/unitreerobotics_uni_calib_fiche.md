---
## unitreerobotics/uni_calib
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Streamline multi-camera calibration (intrinsic, extrinsic, hand-eye) for Unitree robots via a browser-based workbench that automates image capture, runs calibration algorithms, and deploys results to the robot with one click.
**How it works:** UNICALIB is a browser-based tool written in TypeScript/JavaScript (frontend) that communicates with Unitree robots via their SDK to capture live camera feeds. It supports intrinsic calibration (Pinhole with radial/tangential distortion, Fisheye Kannala-Brandt KB4), extrinsic calibration for stereo heads, and hand-eye calibration (eye-in-hand and eye-to-hand modes). Calibration uses chessboard or ChArUco marker detection; results are computed server-side (likely OpenCV-based, though not explicitly stated) and copied to robots running unitree_sdk2 (G1_D, H2-D, Go2, B2) or unitree_legged_sdk (older Go1/A1/B1). Focus verification and board parameter validation provide quality checks during capture.
**Chinese specificity:** Unitree Robotics (Hangzhou) is the vendor; this tool is built specifically for calibrating cameras on Unitree's quadruped (Go2, B2, A1, Go1, B1) and humanoid (H1, G1, H2-D) robots that communicate via the open-source unitree_sdk2 (DDS-based) or unitree_legged_sdk (UDP-based).
**Western equivalent:** Kalibr, Basler pylon Camera Software Suite, and ROS 2 camera_calibration package (Open Robotics) — though UNICALIB is integrated end-to-end with a specific robot platform rather than a general-purpose calibration suite
**Maturity:** Active (★ 7, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/uni_calib
---
