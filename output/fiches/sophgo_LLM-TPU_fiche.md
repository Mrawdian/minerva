---
## sophgo/LLM-TPU [MODIFIÉ]
**Type:** Tool
**Domain:** Embedded
**Relevance score:** 75/100
**Problem solved:** Deploy quantized generative AI models (LLM, VLM, text-to-speech, embedding) on SOPHGO BM1684X/BM1688 TPU accelerators without proprietary toolchains, using HuggingFace weights as input.
**How it works:** Project provides llm_convert.py for direct HuggingFace-to-bmodel compilation, optimized inference kernels targeting BM1684X/BM1688/CV186X TPUs with support for AWQ/GPTQ quantization, KV-cache, and multi-chip parallelism. Reference implementations in Python and C++ cover text generation (Qwen, Llama, DeepSeek), vision-language models (InternVL, MiniCPM, Qwen-VL), audio tasks (Qwen3-TTS), and embedding (Qwen3-Embedding). Pre-compiled bmodels available for download eliminate build dependencies.
**Chinese specificity:** SOPHGO is a Beijing-based semiconductor company specializing in AI accelerator TPUs; BM1684X and BM1688 are indigenous Chinese TPU designs competing with NVIDIA and other Western accelerators in the edge AI space.
**Western equivalent:** NVIDIA TensorRT (proprietary CUDA-only), Qualcomm AI Engine Stack (Snapdragon-specific), MediaTek NeuroPilot (ARM-based edge AI), Hugging Face Optimum with hardware-specific backends (vendor-agnostic but limited TPU coverage)
**Maturity:** Active (★ 325, 61 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/LLM-TPU
---
