---
## sophgo/sophon-sail
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Provides a unified C++ and Python API layer for deploying deep-learning inference on SOPHON TPUs, abstracting hardware acceleration for video decoding, image preprocessing, and model inference.
**How it works:** SAIL (SOPHON Artificial Intelligent Library) wraps libsophon, sophon-ffmpeg, and sophon-opencv, exposing hardware-accelerated video decoding, BMCV (bitmap compute) operations, and TPU inference through a Tensor-based memory management abstraction. Supports three build modes: PCIE (inference card in x86 host), SOC (cross-compilation for ARM embedded target), and ARM_PCIE (cross-compilation for ARM host with SOPHON card). Provides C++ bindings via pybind11 and optional Python interface; compiles to dynamic libraries and headers. Dependencies include CMake, pybind11, spdlog, and third-party prebuilts.
**Chinese specificity:** SAIL targets Sophgo's BM1684/BM1684X/BM1688 TPU inference SoCs (ARM Cortex-A) and CV180x/CV181x/SG200x vision SoCs (T-Head C906 RISC-V cores), enabling deployment of deep-learning models on Sophgo's proprietary accelerators for edge inference in Chinese embedded and industrial applications.
**Western equivalent:** NVIDIA TensorRT, Qualcomm Snapdragon Neural Processing Engine SDK
**Maturity:** Active (★ 20, 3 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/sophon-sail
---
