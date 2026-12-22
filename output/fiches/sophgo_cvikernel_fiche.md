---
## sophgo/cvikernel
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 57/100
**Problem solved:** Generate TPU instructions for Sophgo's BM-series inference accelerators, functioning as an assembly layer to program the tensor processing unit without manual bytecode construction.
**How it works:** bmkernel is a C/C++ library that translates high-level TPU operations into instruction sequences for Sophgo's BM-series SoCs (e.g. BM1880v2). It outputs both dynamic libraries (libbmkernel.so) and static archives (libbmkernel-static.a), plus a readcmdbuf utility for command-buffer inspection. Build is CMake-based with per-chip configuration; no external dependencies are required. The library targets Sophgo's inference SoCs which integrate ARM Cortex-A processor cores with the proprietary TPU accelerator.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM-series TPU inference SoCs that this library targets. The repository provides low-level instruction generation specifically for Sophgo's tensor accelerator architecture.
**Western equivalent:** None — most Western TPU and tensor-core SDKs (NVIDIA CUDA, Intel Xe, Qualcomm Hexagon) are closed-source or vendor-proprietary instruction generators for their own hardware; direct open-source assembly-level TPU instruction libraries for third-party inference accelerators are uncommon in the Western market.
**Maturity:** Active (★ 2, 7 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cvikernel
---
