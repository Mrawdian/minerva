---
## sophgo/cviruntime
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 56/100
**Problem solved:** Execute compiled TPU models (BModel format) on Sophgo chips (BM1880v2 and others) via a C/C++ runtime library. Provides inference execution, profiling, and benchmarking tools for TPU-based vision and deep-learning applications.
**How it works:** cviruntime is a C++ SDK library that loads and executes pre-compiled BModel files on Sophgo TPU inference SoCs. Build via CMake; depends on cvibuilder (model compilation headers), bmkernel (TPU kernel dispatch), and cmodel (cycle-accurate simulator for validation). Supports ARM Cortex-A and T-Head RISC-V targets on BM1684/BM1684X/BM1688 and CV180x/CV181x/SG200x SoCs. Includes test binaries for regression validation and profiling.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM1684/BM1684X/BM1688 TPU inference SoCs and CV180x/CV181x vision SoCs that this runtime targets. The library is part of Sophgo's toolchain for inference deployment on its own silicon.
**Western equivalent:** TensorFlow Lite Runtime (Google), ONNX Runtime (Microsoft), TVM Runtime (Apache Software Foundation)
**Maturity:** Active (★ 5, 12 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cviruntime
---
