---
## sophgo/cvikernel
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 57/100
**Problem solved:** Generate optimized TPU instruction sequences for Sophgo's BM-series inference accelerators, eliminating manual assembly and providing a programmatic interface to encode tensor operations.
**How it works:** bmkernel is a C++ library that accepts high-level tensor operation descriptions and generates low-level TPU instruction codes for Sophgo's BM1880v2 and other BM-series SoCs. It outputs both shared (.so) and static (.a) libraries, plus a command-line tool (readcmdbuf) for instruction inspection. The library has no external dependencies and is built with CMake; compilation targets are specified at build time (e.g., -DCHIP=BM1880v2).
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM-series TPU inference SoCs (BM1880v2, BM1684, BM1684X, BM1688) that this library targets. cvikernel serves as the instruction-generation layer for deploying deep-learning models on Sophgo's proprietary tensor accelerators.
**Western equivalent:** TVM compiler backend (Apache Software Foundation), MLIR with custom TPU dialects (LLVM Project), NVIDIA CUTLASS (NVIDIA) — though none provide exact feature parity for a third-party fabless TPU ISA
**Maturity:** Active (★ 2, 7 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cvikernel
---
