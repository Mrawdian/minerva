---
## Sipeed/MaixCDK
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 45/100
**Problem solved:** Provide a unified C/C++ SDK for building vision and AI applications on Sipeed's Maix boards (MaixCAM with Sophgo SG2002) and Linux, integrating hardware-accelerated neural-network inference, classical computer-vision algorithms (QR/AprilTag detection, color tracking), and peripheral abstractions (camera, display, UART, I2C, SPI, GPIO, PWM, ADC).
**How it works:** MaixCDK is a C/C++ framework layering hardware-accelerated AI inference, OpenCV-based vision, and peripheral I/O on top of the Sophgo SG2002 (MaixCAM) and generic Linux. It wraps on-device model execution (classifier, detector, segmenter), classical vision algorithms (blob tracking, QR/AprilTag recognition), and device drivers (camera sensor, display, serial, I2C, SPI, GPIO, PWM, ADC). The SDK is cross-platform: full support for MaixCAM and MaixCAM-Pro; partial support for generic Linux. Build system handles one-click compilation and online debugging. A parallel Python binding (MaixPy) maintains synchronized APIs.
**Chinese specificity:** Sipeed (Shenzhen) manufactures low-cost development boards including the MaixCAM line built around the Sophgo SG2002 (a Beijing-designed SoC with T-Head RISC-V cores). MaixCDK targets this board family as its primary hardware platform while also supporting generic Linux environments.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft)
**Maturity:** Active (★ 1 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Sipeed/MaixCDK
---
