---
## sophgo/vllm-tpu
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 43/100
**Problem solved:** Enable inference of large language models (LLaMa, Qwen, DeepSeek) on Sophgo's Sophon TPU SG2260 accelerator by adapting vLLM v0.11.0 to support the proprietary TPU backend and quantization schemes (w4a16, FP8, BF16).
**How it works:** Fork of vLLM that integrates Sophgo's TPU runtime library (tpuv7-driver, tpuv7-runtime) for model inference on the SG2260 chip. Supports both Cmodel (CPU-based simulation via oneDNN) and Device (direct TPU hardware) execution modes. Provides Docker images with pre-built environments, model weight reordering cache, and multi-chip topology mapping (c2c). Written in Python (vLLM base) with C++ bindings to the TPU SDK. Tested LLM architectures include Llama, Qwen, DeepSeek, and multimodal variants (LLaVa, Qwen-VL).
**Chinese specificity:** Sophgo (算能科技), a Chinese fabless company, designs the Sophon BM1684/BM1684X/BM1688 TPU inference SoCs and the SG2260 accelerator targeted by this project. The repository bundles models from Chinese communities (ModelScope, Gitee AI) and includes optimizations for quantization formats commonly deployed in Alibaba's Qwen and Baidu ecosystem.
**Western equivalent:** vLLM (Meta), TensorRT-LLM (NVIDIA), Ollama (open-source)
**Maturity:** Experimental (★ 10, 1 forks, updated 2025-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/vllm-tpu
---
