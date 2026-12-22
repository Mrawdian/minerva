---
## sophgo/LLM-TPU
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 75/100
**Problem solved:** Deploy quantized generative AI models (LLM, VLM, text-to-speech, embedding) on Sophgo's BM1684X/BM1688 TPU inference accelerators without manual layer-by-layer optimization; the project provides model converters (HuggingFace → bmodel), runtime stacks, and reference implementations for inference.
**How it works:** LLM-TPU is an inference framework that accepts HuggingFace model weights via a Python converter script (llm_convert.py), compiles them to Sophgo's proprietary bmodel format, and executes on BM1684X/BM1688 TPU SoCs (ARM Cortex-A cores). The stack includes Python and C++ demo applications for text generation, vision-language tasks (image/video input), audio processing (TTS, embeddings), and multi-chip parallelism. Models support AWQ/GPTQ quantization and KV-cache optimization for lower latency.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip company, maintains this project as the official inference stack for its BM1684X/BM1688 TPU accelerators; the BM-series are purpose-built for edge generative AI on x86 and ARM servers, as well as embedded appliances in Chinese IoT deployments.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), vLLM (UC Berkeley)
**Maturity:** Active (★ 325, 61 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/LLM-TPU
---
