---
## sophgo/libsophon
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 71/100
**Problem solved:** Provides Linux kernel drivers and runtime libraries (bmlib, TPU runtime, bmcv) for Sophgo's BM168x and SG200x AI inference SoCs, enabling application code to invoke TPU, VPU, JPU, and VPP accelerators.
**How it works:** libsophon comprises Linux kernel drivers (for TPU/VPU/JPU/VPP modules), bmlib runtime abstraction layer, TPU inference runtime with static quantization support (int8), bmcv image processing library, and administrative tools (bm-smi). Written in C/C++; built with CMake/Ninja; supports x86_64 PCIe host, ARM64, and Loongarch64 via cross-compilation toolchains; firmware loaded via /lib/firmware. Test programs include bmrt_test for inference and bm-smi for device monitoring.
**Chinese specificity:** Sophgo (算能科技) is a Beijing-based fabless chip company that designs the BM1684/BM1684X/BM1688 TPU inference SoCs (with ARM Cortex-A cores) and CV180x/CV181x/SG200x vision SoCs (built on T-Head C906 RISC-V cores, with SG2000/SG2002 also carrying Cortex-A53) that this runtime targets; also supports SG2042/SG2044 RISC-V server CPUs.
**Western equivalent:** NVIDIA CUDA Toolkit, Intel OpenVINO, Qualcomm Hexagon SDK
**Maturity:** Active (★ 28, 17 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/libsophon
---
