---
## sophgo/LLM-TPU [UPDATED]
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Deploy mainstream generative AI models (LLM, VLM, embeddings, TTS) on Sophgo BM1684X/BM1688 TPU inference SoCs without writing low-level TPU code. Provides one-click model compilation from HuggingFace weights to bmodel format and reference inference implementations.
**How it works:** LLM-TPU is a compiler and runtime framework that converts popular open-source models (Qwen, Llama, DeepSeek, InternVL, MiniCPM, etc.) to Sophgo's proprietary bmodel intermediate representation via llm_convert.py, then executes them on BM1684X/BM1688 (ARM Cortex-A cores with integrated TPU blocks). The project supplies Python and C++ reference implementations for each model, supporting quantization (AWQ/GPTQ), KV-cache optimization, and multi-chip parallelism. Inference runs on the ARM host CPU or offloads compute to the TPU block.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless semiconductor company, designs the BM1684X/BM1688 TPU inference SoCs which this repository targets. The project is officially maintained by Sophgo and enables deployment of mainstream AI models on its proprietary TPU architecture.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Apache TVM (Apache Software Foundation)
**Maturity:** Active (★ 325, 61 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/LLM-TPU
---
