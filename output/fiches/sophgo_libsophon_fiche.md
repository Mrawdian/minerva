---
## sophgo/libsophon
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 71/100
**Problem solved:** Provides Linux kernel drivers and runtime libraries for Sophgo AI accelerator chips (TPU, VPU, JPU, VPP modules), enabling integration of Sophgo processors into embedded and edge AI systems without proprietary binary dependencies.
**How it works:** libsophon comprises Linux kernel drivers (sg_x86_pcie_device module), bmlib runtime library, TPU runtime, bmcv (computer vision library), and system tools (bm-smi). Written in C/C++, it uses CMake/Ninja build system and supports cross-compilation for x86_64, ARM64 (aarch64), and loongarch64 architectures via toolchain files. Firmware loading via /lib/firmware mechanism; includes bmrt_test for inference validation on static quantized models.
**Chinese specificity:** Sophgo is a Chinese AI chip vendor; libsophon is the official driver and runtime stack for its BM1684x and related processors. No integration with WeChat/Alipay/Baidu services; purely a hardware enablement layer specific to Sophgo's TPU/VPU/JPU/VPP IP blocks.
**Western equivalent:** NVIDIA CUDA driver stack with libnvjitlink (GPU acceleration), Xilinx Runtime (XRT) for FPGA heterogeneous compute, Intel OpenVINO runtime for x86 inference accelerators
**Maturity:** Active (★ 28, 17 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/libsophon
---
