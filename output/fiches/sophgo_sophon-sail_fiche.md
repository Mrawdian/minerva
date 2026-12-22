---
## sophgo/sophon-sail
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Provides a unified C++ and Python API for deploying deep-learning inference on SOPHON TPUs, abstracting hardware acceleration for video decoding, image preprocessing, and model inference. Eliminates the need for direct libsophon calls and simplifies integration of vision pipelines on Sophgo's BM-series and CV-series processors.
**How it works:** SAIL wraps libsophon, sophon-ffmpeg, and sophon-opencv into a Tensor-based abstraction layer. The C++ frontend uses pybind11 for Python bindings; supports three deployment modes: PCIe (discrete TPU cards on x86 hosts), SoC (cross-compiled for ARM Cortex-A cores on Sophgo BM168x and CV180x/CV181x processors), and ARM PCIe (ARM hosts with discrete BM cards). Build system uses CMake with configurable compile targets; dependencies include spdlog for logging and prebuild third-party libraries. Python 3 and cross-compiler toolchains are required for non-x86 targets.
**Chinese specificity:** Developed by Sophgo (算能), a Beijing-based fabless chip company. The library directly targets Sophgo's BM1684/BM1684X/BM1688 TPU SoCs and CV180x/CV181x vision processors used in Milk-V Duo and other RISC-V/ARM embedded boards.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), TVM compiler stack (Apache Software Foundation), MediaPipe (Google)
**Maturity:** Active (★ 20, 3 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophon-sail
---
