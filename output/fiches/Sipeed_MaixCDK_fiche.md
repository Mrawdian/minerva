---
## Sipeed/MaixCDK
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 45/100
**Problem solved:** Provide a unified C/C++ SDK for edge AI inference, machine vision, and IoT on Sipeed Maix-series boards and Linux, abstracting hardware-specific peripheral interfaces (camera, display, accelerators) and offering pre-built wrappers for common algorithms (object detection, segmentation, QR/AprilTag recognition).
**How it works:** MaixCDK is a C/C++ library layering over Sipeed Maix hardware (MaixCAM, MaixCAM-Pro) and generic Linux, exposing APIs for AI model execution (hardware-accelerated inference), OpenCV-based vision pipelines, and UART/I2C/SPI/GPIO/PWM/ADC peripherals. Core dependencies include OpenCV; models are executed via platform-specific accelerators. Parallel Python bindings (MaixPy) maintain API parity. Build system is CMake-based with one-command compilation and online debugging support.
**Chinese specificity:** Sipeed is a Chinese embedded systems vendor specializing in RISC-V and AI accelerator boards; MaixCDK targets Sipeed's proprietary MaixCAM line, which integrates Kendryte K230 SoC (a Sipeed/Canaan-designed RISC-V chip with neural processing capabilities) and other Sipeed hardware. The ecosystem is tightly coupled to Sipeed's commercial platform (MaixVision IDE, MaixHub app store).
**Western equivalent:** OpenCV (computer vision library), TensorFlow Lite (inference), Pico SDK (bare-metal cross-platform embedded C), NVIDIA Jetson Linux SDK (edge AI + vision on SoM)
**Maturity:** Active (★ 1, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Sipeed/MaixCDK
---
