---
## sophgo/libsophon
**Type:** Driver
**Domain:** Embedded
**Relevance score:** 71/100
**Problem solved:** Provide Linux drivers and runtime libraries (kernel modules, TPU/VPU/JPU/VPP runtime, image/video codec libraries) to enable inference and media processing workloads on Sophgo BM168x and SG200x AI acceleration SoCs.
**How it works:** libsophon comprises Linux kernel drivers (TPU, VPU, JPU, VPP modules), bmlib runtime library, TPU inference runtime (bmrt), and bmcv image-processing library. Build system uses CMake with Ninja or Make. Supports x86_64 PCIe host (x86 and ARM64 targets) and LoongArch64 cross-compilation via toolchain files. Firmware loading and device initialization via bm-smi utility. Test suite includes bmrt_test for static INT8 inference on BM1684x.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM1684/BM1684X/BM1688 TPU inference SoCs (ARM Cortex-A cores) and CV180x/SG200x vision SoCs (T-Head C906/C908 RISC-V + ARM Cortex-A53 hybrid) that this driver and runtime target.
**Western equivalent:** NVIDIA CUDA Driver + CUDA Runtime (NVIDIA), Intel OpenVINO (Intel), Qualcomm Hexagon SDK (Qualcomm)
**Maturity:** Active (★ 28, 17 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/libsophon
---
