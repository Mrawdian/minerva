---
## sophgo/sophon-sail
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Provides a unified C++ and Python API layer for deploying deep-learning inference on SOPHON TPUs, abstracting hardware acceleration for video decoding, image preprocessing, and model inference.
**How it works:** SAIL (SOPHON Artificial Intelligent Library) wraps low-level libsophon, sophon-ffmpeg, sophon-opencv, and bmruntime APIs. It offers C++ bindings (via CMake build system) and Python bindings (via pybind11) for inference, video decoding, and image processing with hardware acceleration on SOPHON SoCs. Supports compilation modes: PCIe (x86 host), SOC (cross-compile for ARM Cortex-A on SOPHON SoCs), and arm_PCIe (cross-compile for ARM hosts with BM168x TPU cards). Tensor memory is auto-managed.
**Chinese specificity:** SAIL targets Sophgo (算能) SOPHON TPU-equipped SoCs (BM1684/BM1684X/BM1688 series with ARM Cortex-A cores). The library is designed to simplify deployment workflows on Sophgo's inference hardware.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), TVM (Apache)
**Maturity:** Active (★ 20, 3 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophon-sail
---
