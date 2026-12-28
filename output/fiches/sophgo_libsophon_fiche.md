---
## sophgo/libsophon [UPDATED]
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 71/100
**Problem solved:** Provides a Linux kernel driver and userspace runtime library stack (TPU/VPU/JPU/VPP modules, bmlib, TPU runtime, bmcv image processing) to execute inference workloads on Sophgo BM168x and SG200x AI accelerators.
**How it works:** libsophon comprises Linux kernel drivers for TPU, VPU, JPU, and VPP hardware units; a runtime library (bmlib) for memory and device management; a TPU inference runtime (bmrt) supporting static INT8 quantized models; and bmcv for image/video processing on-chip. Written in C/C++, it builds via CMake/Ninja targeting PCIe (x86_64, ARM64) and LoongArch64 host architectures, with cross-compilation toolchains provided. TPU models are loaded and executed through bmrt_test and other runtime utilities; firmware binaries (a53lite_pkg.bin) are loaded into the BM1684/BM1684X Socs (ARM Cortex-A CPU + dedicated accelerators).
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM168x TPU inference SoCs and SG200x vision SoCs (which combine T-Head RISC-V C906 cores with ARM Cortex-A53 on SG2002) that this runtime targets. The library is essential to operating Sophgo accelerators deployed in Milk-V Duo boards and edge inference appliances.
**Western equivalent:** NVIDIA CUDA Toolkit, Intel oneAPI, Qualcomm Hexagon SDK
**Maturity:** Active (★ 28, 17 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/libsophon
---
