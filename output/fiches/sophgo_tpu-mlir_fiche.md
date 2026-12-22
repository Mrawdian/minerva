---
## sophgo/tpu-mlir
**Type:** Tool
**Domain:** Embedded / Edge AI
**Relevance score:** 70/100
**Problem solved:** Convert pre-trained neural networks from PyTorch, ONNX, TFLite, and Caffe into optimized bmodel binaries for Sophgo TPUs, with integrated quantization (INT8/F16/BF16), calibration, and LLM-specific compilation pipelines (prefill/decode separation with optional history KV caching).
**How it works:** MLIR-based compiler frontend that accepts models from mainstream frameworks, lowers them through custom dialects (Top, Tpu), applies pattern rewrites and layer-group memory planning, then generates TPU instruction streams. Implemented in C++ and Python; relies on LLVM/MLIR infrastructure. Provides llm_convert.py for HuggingFace LLM conversion, model_transform.py for vision models, model_runner for inference validation, and a simulator/visualizer toolkit. Targets Sophgo TPU architectures (bm1684x cited in examples).
**Chinese specificity:** Developed by Sophgo, a Chinese semiconductor vendor focused on AI accelerators and TPU design. No compliance with Chinese technical standards mentioned; ties are organizational rather than ecosystem-specific.
**Western equivalent:** TVM (Apache), LLVM/MLIR compiler infrastructure (LLVM Foundation), TensorFlow Lite toolchain (Google)
**Maturity:** Stable (★ 1037, 234 forks, updated 2026-11)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/tpu-mlir
---
