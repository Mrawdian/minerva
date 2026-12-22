---
## sophgo/tpu-mlir
**Type:** Tool
**Domain:** Edge AI
**Relevance score:** 70/100
**Problem solved:** Convert trained neural networks (PyTorch, ONNX, TFLite, Caffe) into optimized bmodel binaries for inference on Sophgo TPU SoCs, with integrated quantization (INT8, BF16, F16), calibration, and LLM-specific tooling.
**How it works:** TPU-MLIR is an MLIR-based compiler framework that accepts models from multiple frontends, lowers them through clean dialect layers (Top, Tpu), applies quantization passes (supporting symmetric/asymmetric INT8, AWQ, GPTQ, AutoRound), performs memory planning via layer-group scheduling, and emits bmodel executables. Written in C++ (compiler core) with Python bindings for model transformation and LLM conversion. Targets Sophgo BM1684, BM1684X, and BM1688 ARM-based TPU inference SoCs, plus SG200x RISC-V vision SoCs. Ships as a Docker container with prebuilt wheels and optional source build; includes model_runner, model_tool, accuracy validators, and a simulator.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, designs the BM-series TPU inference SoCs and SG200x/SG2000/SG2002 vision processors around which this compiler is purpose-built. The toolchain enables efficient inference of Hugging Face LLMs (Qwen, MiniCPM-V, etc.) and vision models (YOLOv5) on Sophgo hardware.
**Western equivalent:** TensorFlow Lite Converter (Google), PyTorch Mobile (Meta), ONNX Runtime (Microsoft)
**Maturity:** Stable (★ 1037, 234 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/tpu-mlir
---
