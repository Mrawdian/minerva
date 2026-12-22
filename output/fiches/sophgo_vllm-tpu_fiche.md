---
## sophgo/vllm-tpu
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 43/100
**Problem solved:** Port vLLM large-language-model inference framework to run quantized and full-precision LLMs (Llama, Qwen, DeepSeek) on Sophgo's Sophon TPU SG2260 accelerator, with support for FP16, BF16, FP8, and 4-bit weight quantization.
**How it works:** Fork of vLLM v0.11.0 adapted for Sophgo's TPU backend via tpuv7 driver and runtime (Linux x86-64). Supports both C-model (CPU emulation with oneDNN acceleration) and device inference modes on SG2260 TPU. Includes model weight reordering cache and Docker deployment with shared-memory and device mapping. Models are downloaded from HuggingFace/ModelScope; inference server runs on port 8080.
**Chinese specificity:** Sophgo (Beijing, fabless) designed the SG2260 TPU inference SoC as an evolution of their BM-series TPUs. This port enables Sophgo's accelerator to run mainstream LLM workloads via vLLM's serving API.
**Western equivalent:** TensorRT-LLM (NVIDIA), Ollama (Jared Kaplan et al.)
**Maturity:** Experimental (★ 10, 1 forks, updated 2025-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/vllm-tpu
---
