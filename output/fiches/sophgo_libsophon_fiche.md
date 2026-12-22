---
## sophgo/libsophon
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 71/100
**Problem solved:** Provides Linux drivers and runtime libraries for Sophgo AI inference SoCs (BM1684/BM1684X/BM1688 TPU, CV180x/CV181x vision processors), enabling third-party applications to offload compute to the TPU and access video/image processing accelerators.
**How it works:** libsophon comprises Linux kernel drivers (TPU, VPU, JPU, VPP modules), runtime libraries (bmlib for resource management, TPU runtime for model execution, bmcv for computer vision), and development headers. Build system uses CMake with Ninja or Make; supports cross-compilation to ARM64, LoongArch64, and x86_64 PCIe targets. Firmware images (a53lite_pkg.bin) must be installed to /lib/firmware. Test binaries include bm-smi (device management) and bmrt_test (inference validation).
**Chinese specificity:** Sophgo (算能科技) is a Chinese fabless chip company that develops the BM168x TPU inference SoCs and CV18x/SG200x vision processors. libsophon is the first-party driver and runtime stack for these Sophgo chips used in edge AI and embedded vision applications.
**Western equivalent:** NVIDIA CUDA (NVIDIA), Intel OpenVINO (Intel), Qualcomm Hexagon SDK (Qualcomm)
**Maturity:** Active (★ 28, 17 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/libsophon
---
