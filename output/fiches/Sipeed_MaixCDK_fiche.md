---
## Sipeed/MaixCDK
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 45/100
**Problem solved:** Provide a unified C/C++ SDK for building vision and AI applications on Sipeed Maix boards (MaixCAM with Sophgo SG2002 SoC), abstracting hardware acceleration and peripheral I/O so developers do not need to write low-level drivers.
**How it works:** MaixCDK is a C/C++ framework layered atop Sipeed's Maix series boards; it wraps hardware-accelerated AI inference (classification, detection, segmentation), OpenCV-based vision algorithms (color detection, QR/AprilTag recognition, line following), and common peripherals (UART, I2C, SPI, GPIO, PWM, ADC, camera, display). Built on Linux for MaixCAM (Sophgo SG2002, T-Head C906 core) and common Linux systems. Accompanied by MaixPy (Python bindings with synchronized APIs), MaixVision (IDE with live image preview), and MaixHub (application repository). Compilation uses CMake and one-command build scripts.
**Chinese specificity:** Sipeed (矽速科技, Shenzhen) designs low-cost development boards including the MaixCAM series; MaixCDK targets Sopho's SG2002 SoC, which integrates a T-Head C906 RISC-V core. The SDK is part of Sipeed's integrated ecosystem (MaixCDK + MaixPy + MaixVision + MaixHub) for rapid prototyping on accessible Chinese hardware platforms.
**Western equivalent:** OpenCV (Itseez/Intel), MediaPipe (Google), ONNX Runtime (Microsoft), TensorFlow Lite (Google)
**Maturity:** Active (★ 1 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Sipeed/MaixCDK
---
