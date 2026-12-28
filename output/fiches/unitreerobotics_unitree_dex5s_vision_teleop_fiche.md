---
## unitreerobotics/unitree_dex5s_vision_teleop
**Type:** Application
**Domain:** Robotics
**Relevance score:** 66/100
**Problem solved:** Enable real-time monocular vision-based teleoperation of the Unitree Dex5-S dexterous hand, mapping bare-hand RGB keypoints to robot joint angles without depth sensors or data gloves. The system includes adaptive fingertip retargeting tuned for the hand's kinematics and a web-based monitoring console.
**How it works:** Python 3.10 application on Linux x86_64 with two hand-pose backends: MediaPipe (CPU-based 2D keypoint detection) and HaMeR (GPU-accelerated 3D hand mesh recovery via NVIDIA CUDA). USB camera input feeds into real-time pose tracking; a kinematic retargeting engine maps detected hand keypoints to Dex5-S joint angles; MuJoCo simulation renders the target pose in real time. A Flask-based web console (port 8090) streams 3D skeleton and robot state via WebSocket. Physical control communicates over Unitree's SDK2 (DDS-based) to the actual hardware. Calibration workflow uses five-gesture sequences to adapt to new camera models or operators.
**Chinese specificity:** Unitree Robotics (Hangzhou) manufactures quadruped and humanoid robots, end-effector actuators, and dexterous hands; this project specifically targets the Dex5-S hand as the teleoperation target. The codebase integrates Unitree's proprietary SDK2 for robot communication.
**Western equivalent:** Mobile ALOHA, Surya OCR hand-tracking variants (Datalab), LeRobot (Hugging Face)
**Maturity:** Active (★ 12, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/unitree_dex5s_vision_teleop
---
