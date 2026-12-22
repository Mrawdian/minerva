---
## sophgo/cvikernel
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 57/100
**Problem solved:** Generate TPU instructions for Sophgo's BM-series inference accelerators, analogous to assembly-level code generation for a processor instruction set. Provides a C/C++ API to programmatically emit TPU microcode without manual instruction encoding.
**How it works:** bmkernel is a C++ library that accepts high-level TPU operation descriptions and outputs low-level instruction binaries for execution on Sophgo BM-series TPUs (BM1880v2 is the primary supported target). It compiles via CMake and produces both shared and static libraries (libbmkernel.so, libbmkernel-static.a), with no external dependencies. The output includes a command-buffer reader utility (readcmdbuf) and header files exposing the kernel API; the README indicates support for multiple chip variants, though the build example shows BM1880v2.
**Chinese specificity:** Sophgo (算能科技) is a Chinese fabless chip company specializing in AI-inference SoCs; this library targets Sophgo's BM1684/BM1684X/BM1688 TPU-based inference accelerators, which are deployed in Chinese AI-edge devices and data centers.
**Western equivalent:** NVDLA compiler (NVIDIA), TVM (Apache Software Foundation) — though these target different accelerator architectures or broader ML compilation stacks rather than a single vendor's TPU instruction set.
**Maturity:** Active (★ 2, 7 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cvikernel
---
