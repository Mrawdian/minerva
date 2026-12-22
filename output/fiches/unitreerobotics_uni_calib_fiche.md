---
## unitreerobotics/uni_calib
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Streamline intrinsic, extrinsic, and hand-eye camera calibration for Unitree robots via a browser-based workbench that automates image capture, runs calibration algorithms, and deploys results directly to the robot without manual file transfer.
**How it works:** UNICALIB is a web application (browser-based GUI) for multi-stage camera calibration. It supports intrinsic calibration (Pinhole and Fisheye KB models) using plain chessboard or ChArUco boards; extrinsic calibration for stereo head pairs; and hand-eye calibration (eye-in-hand and eye-to-hand modes) for Unitree quadrupeds and humanoids. Live capture integrates with Unitree robots (Go2, B2, H1, G1, etc.) via their DDS middleware; custom calibration also accepts pre-recorded image folders. Output includes 3D validation views and one-click deployment to the robot. The core calibration engine uses OpenCV algorithms (intrinsic: standard distortion coefficients k1, k2, p1, p2, k3; extrinsic: multi-view geometry). Language bilingual Chinese/English.
**Chinese specificity:** Built and maintained by Unitree Robotics (Hangzhou), a leading Chinese quadruped and humanoid robot manufacturer. The tool is tightly integrated with Unitree's current robot lineup (Go2, B2, H1, G1, R1-A7-D, H2-D) and their DDS-based unitree_sdk2 communication stack.
**Western equivalent:** ROS 2 camera_calibration package (Open Robotics), Kalibr (ETH Zurich, Multi-cam + IMU calibration suite)
**Maturity:** Active (★ 7, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/uni_calib
---
