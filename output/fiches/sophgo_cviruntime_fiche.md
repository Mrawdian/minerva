---
## sophgo/cviruntime
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 56/100
**Problem solved:** Provide a runtime library and testing tools for deploying trained neural networks on Sophgo TPU-based SoCs (BM1880v2 and others), supporting model loading, inference execution, and performance benchmarking.
**How it works:** cviruntime is a C/C++ SDK library that interfaces with Sophgo's TPU inference accelerators. It depends on cvibuilder (model compiler), bmkernel (TPU kernel library), and optionally cmodel (C-model simulator for verification). The build system uses CMake and targets specific chips (e.g., BM1880v2). It includes test tools such as test_bmnet_bmodel for regression testing and profiling of compiled .bmodel files on image inputs.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM1684/BM1684X/BM1688 TPU inference SoCs and CV180x/CV181x vision SoCs that this runtime targets. The library enables inference deployment on Sophgo's proprietary TPU architecture across their SoC product line.
**Western equivalent:** TensorFlow Lite Runtime (Google), ONNX Runtime (Microsoft), TVM Runtime (Apache Software Foundation), LibTorch/PyTorch Mobile
**Maturity:** Active (★ 5, 12 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cviruntime
---
