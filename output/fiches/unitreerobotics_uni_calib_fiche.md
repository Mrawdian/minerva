---
## unitreerobotics/uni_calib
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Streamline camera calibration (intrinsic, extrinsic, hand-eye) for Unitree robots by automating image capture, board detection, and coefficient computation in a browser-based interface, eliminating manual OpenCV workflows and enabling one-click deployment of calibration results to the robot.
**How it works:** UNICALIB is a browser-based workbench that guides users through camera calibration tasks (intrinsic, extrinsic, hand-eye) with live image capture from supported Unitree robot models (G1_D, G1, R1-A7-D, H2-D via their native protocol) or custom image folders. It supports pinhole and fisheye (Kannala-Brandt KB4) camera models, plain chessboard and ChArUco boards, automatic stillness/focus/blur detection during capture, and exports calibration coefficients in a format copy-able to the robot. The interface is bilingual (Mandarin Chinese / English) and runs entirely client-side in the browser.
**Chinese specificity:** Unitree Robotics (宇树科技, Hangzhou) manufactures quadruped and humanoid robots (Go2, B2, H1, G1 series); UNICALIB is purpose-built to calibrate their on-board camera arrays via native robot communication protocols.
**Western equivalent:** ROS camera_calibration package (Open Robotics), Kalibr (Autonomous Systems Lab ETH Zurich)
**Maturity:** Active (★ 7, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/uni_calib
---
