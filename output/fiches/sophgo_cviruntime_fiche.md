---
## sophgo/cviruntime
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 56/100
**Problem solved:** Provides a C/C++ runtime library and testing tools for deploying neural network models on Sophgo's TPU inference SoCs (BM1684/BM1684X/BM1688 and CV180x/CV181x). Abstracts hardware complexity so developers can load and execute .bmodel compiled inference graphs without direct TPU programming.
**How it works:** cviruntime is a runtime SDK written in C/C++ that interfaces with Sophgo's compiler-generated .bmodel files and TPU kernel libraries (bmkernel). It includes test utilities (test_cvimodel, test_bmnet_bmodel) for model validation and benchmarking on specific SoCs (e.g., BM1880v2). The build supports multiple execution modes: native TPU execution via bmkernel, or instruction-set simulation via cmodel. Dependencies include cvibuilder (model header generation) and either bmkernel or cmodel for execution.
**Chinese specificity:** Sophgo (算能科技) is a Shanghai-based fabless chip company that manufactures BM1684/BM1684X/BM1688 TPU inference SoCs (ARM Cortex-A cores) and CV180x/CV181x vision SoCs (T-Head C906 RISC-V cores). This runtime is the official SDK for deploying models on Sophgo's TPU-accelerated inference hardware.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Apache TVM (open-source)
**Maturity:** Active (★ 5, 12 forks, updated 2026-11)
**Language:** English
**GitHub:** https://github.com/sophgo/cviruntime
---
