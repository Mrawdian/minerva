---
## unitreerobotics/uni_calib
**Type:** Tool
**Domain:** Robotics
**Relevance score:** 61/100
**Problem solved:** Streamline multi-camera calibration (intrinsic, extrinsic, hand-eye) for quadruped and humanoid robots by automating image capture, calibration computation, and result deployment through a browser-based interface, eliminating manual calibration workflows and reducing setup time.
**How it works:** Browser-based workbench for Unitree robots (G1, H2, R1, etc.) supporting intrinsic calibration (OpenCV pinhole k1/k2/p1/p2/k3, Kannala-Brandt KB4 fisheye), extrinsic (stereo pairs), and hand-eye calibration (eye-in-hand and eye-to-hand modes). Accepts chessboard or ChArUco boards; performs real-time focus guidance, board parameter validation, blur/glare detection, and corner localization. Results (JSON/YAML) deployable to robot via one-click copy. Bilingual UI (Chinese/English). No explicit external library list provided in README.
**Chinese specificity:** Hosted on Gitee/GitHub by unitreerobotics (Unitree Robotics, a Chinese quadruped/humanoid robot manufacturer); no particular Chinese specificity beyond the author beyond targeting their proprietary robot platforms.
**Western equivalent:** OpenCV calibration tools (cv2.calibrateCamera, cv2.fisheye.calibrate), Kalibr (ETH Zurich, multi-camera extrinsic), ROS industrial hand-eye calibration packages
**Maturity:** Active (★ 7, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/unitreerobotics/uni_calib
---
