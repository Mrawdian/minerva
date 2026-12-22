---
## sophgo/cviruntime
**Type:** Library
**Domain:** Embedded
**Relevance score:** 56/100
**Problem solved:** Provide a runtime library and SDK for developing applications targeting the SOPHGO TPU (specifically BM1880v2), enabling model inference without direct access to proprietary compiler toolchains. Includes testing, benchmarking, and profiling tools for TPU-accelerated workloads.
**How it works:** cviruntime is a C/C++ library that links against compiled BMODEL files (SOPHGO's model format) generated upstream by cvibuilder. It supports two execution modes: direct TPU execution via bmkernel, or reference simulation via cmodel. The runtime integrates with cmake-based build systems and provides test utilities (test_cvimodel, test_bmnet_bmodel) for validating inference on BM1880v2 SoC. Dependencies include cvibuilder (header generation), bmkernel (TPU kernel calls), and optionally cmodel (CPU reference implementation).
**Chinese specificity:** SOPHGO is a Beijing-based semiconductor vendor specializing in AI/ML accelerators and TPU design. This project is the official runtime for SOPHGO's BM1880v2 SoC, deeply integrated into their inference deployment pipeline and representative of Chinese industrial AI edge acceleration efforts.
**Western equivalent:** TensorFlow Lite (Google), TVM Runtime (Apache), NVIDIA TensorRT (inference-only subset)
**Maturity:** Active (★ 5, 12 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cviruntime
---
