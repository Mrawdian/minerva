---
## Sipeed/MaixPy
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 47/100
**Problem solved:** Provide a Python-based SDK for rapid prototyping of edge AI and multimedia applications on low-cost SoC platforms (MaixCAM with Sophgo SG2002), combining on-device inference, camera/display I/O, and audio/vision preprocessing without requiring C/C++ compilation.
**How it works:** MaixPy is a Python framework built on top of a C/C++ backend (and companion C/C++ SDK with identical API) that wraps hardware peripherals (UART, I2C, camera, display), inference engines, and digital signal processing. It targets the MaixCAM series (Sophgo SG2002, containing T-Head CPU cores and NPU). The framework includes a MaixVision IDE for interactive development and integrates with MaixHub, an online platform for model training and deployment. The runtime supports on-device neural network inference (MobileNetV2 and other architectures) and video streaming.
**Chinese specificity:** Sipeed (矽速科技), a Shenzhen maker of low-cost AI camera boards and modules, designs the MaixCAM hardware that MaixPy targets; the MaixCAM2 and MaixCAM-Pro use Sophgo SG2002, a chip designed by Beijing Sophgo around T-Head RISC-V cores. MaixHub provides a free cloud training service native to Chinese developers.
**Western equivalent:** OpenMV (OpenMV Cam), TensorFlow Lite for Microcontrollers (Google), Jetson Nano SDK (NVIDIA)
**Maturity:** Active (★ 2 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Sipeed/MaixPy
---
