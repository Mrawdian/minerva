---
## sophgo/LLM-TPU
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Deploy mainstream generative AI models (LLMs, vision-language models, embeddings, TTS, reranking) on Sophgo BM1684X/BM1688 TPU inference SoCs via automated model compilation from HuggingFace weights to bmodel format, with support for quantization and multi-chip inference.
**How it works:** LLM-TPU provides a Python-based compilation pipeline (`llm_convert.py`) that converts HuggingFace model weights directly to Sophgo bmodel format for TPU execution. The framework supports a wide range of generative models (Qwen, Llama, DeepSeek, InternVL, MiniCPM, etc.) with both Python and C++ reference implementations. Models are optimized via AWQ/GPTQ quantization, dynamic compilation, KV-cache management, and multi-chip parallelism. BM1684X and BM1688 are ARM Cortex-A based TPU SoCs with dedicated tensor acceleration for inference workloads.
**Chinese specificity:** Sophgo (算能科技) is a Chinese fabless AI-chip company whose BM1684X/BM1688 TPU lines are the target inference accelerators; the repository is officially maintained by Sophgo as the primary deployment framework for their tensor processor cores.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), MobileNet runtimes, Qualcomm SNPE
**Maturity:** Active (★ 325, 61 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/LLM-TPU
---
