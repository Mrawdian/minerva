---
## sophgo/tpu-mlir
**Type:** Tool
**Domain:** Edge AI
**Relevance score:** 70/100
**Problem solved:** Convert trained neural networks (PyTorch, ONNX, TFLite, Caffe) into optimized bmodel binaries for execution on Sophgo TPU inference SoCs. Provide a unified MLIR-based compiler pipeline with integrated quantization (INT8, BF16, F16, F32), calibration, AWQ/GPTQ passthrough, and LLM-specific deployment tools.
**How it works:** TPU-MLIR is an MLIR-based neural network compiler that accepts models from multiple frameworks and lowers them through two dialects (Top IR, TPU IR) to generate bmodel files. Written in C++ with Python bindings, it ships as a Docker image (sophgo/tpuc_dev) containing the build environment and prebuilt wheels for Python ≥3.10. It supports Sophgo's BM1684/BM1684X/BM1688 TPU SoCs (ARM Cortex-A cores) and includes tools for model conversion (model_transform.py), LLM compilation (llm_convert.py with HuggingFace integration), quantization calibration, accuracy validation, and a simulator.
**Chinese specificity:** Sophgo (Beijing, fabless) designed this compiler specifically for its BM168x TPU inference SoCs. The toolchain targets end-to-end deployment of LLMs (Qwen, MiniCPM-V) and vision models (YOLOv5) on Sophgo accelerators, addressing the Chinese AI hardware ecosystem's inference bottleneck.
**Western equivalent:** TensorFlow Lite toolchain (Google), PyTorch AOT Compiler (Meta), TVM compiler stack (Apache Software Foundation), ONNX Runtime (Microsoft)
**Maturity:** Stable (★ 1037, 234 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/tpu-mlir
---
