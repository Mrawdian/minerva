---
## sophgo/tpu-mlir
**Type:** Tool
**Domain:** Edge AI
**Relevance score:** 70/100
**Problem solved:** Convert pre-trained neural networks from PyTorch, ONNX, TFLite, and Caffe into optimized bmodel binaries for execution on Sophgo TPU inference SoCs (BM1684/BM1684X/BM1688), with integrated quantization (INT8, BF16, F16), calibration, and LLM-specific compilation pipelines.
**How it works:** TPU-MLIR is a compiler framework built on top of LLVM/MLIR that lowers neural networks through two custom dialects (Top and Tpu) and applies pattern-based optimizations, layer-group memory planning, and quantization passes. Front-ends parse PyTorch, ONNX, TFLite, and Caffe models; the IR pipeline includes support for quantization schemes (symmetric/asymmetric INT8, AWQ, GPTQ, AutoRound), and outputs bmodel files. It includes auxiliary tools (model_runner, model_tool, simulator, visualizer) and ships as both a Docker image and Python wheel. Primary language: C++ (compiler internals) with Python (user-facing conversion scripts and tools).
**Chinese specificity:** Sophgo (算能科技) is a Shanghai-based fabless semiconductor company that designs the BM1684/BM1684X/BM1688 TPU inference SoCs (ARM Cortex-A cores) for which TPU-MLIR generates optimized binaries. The toolkit includes one-shot conversion for HuggingFace LLMs (Qwen, MiniCPM-V) targeting these Sophgo accelerators.
**Western equivalent:** TensorFlow Lite Converter (Google), ONNX Runtime (Microsoft), Apache TVM (open source), TensorRT (NVIDIA)
**Maturity:** Stable (★ 1037, 234 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/tpu-mlir
---
