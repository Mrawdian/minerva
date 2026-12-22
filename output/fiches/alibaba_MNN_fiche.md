---
## alibaba/MNN
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Deploy deep learning models for inference and training on mobile devices, embedded systems, and IoT platforms with minimal memory footprint and low latency. MNN-LLM extends this to run large language models locally on phones and edge devices without cloud connectivity.
**How it works:** MNN is a C++ inference and training framework with multi-backend support (CPU, GPU, NPU, Hexagon DSP). It includes MNN-LLM for LLM deployment (supporting Qwen, Baichuan, Zhipu, LLAMA), MNN-Diffusion for stable diffusion inference, and MNN-Pocket-0.3B, a 300M-parameter language model with INT4 quantization (173 MB on-device size, 350 tok/s on iPhone). Backend abstraction includes Qualcomm Hexagon DSP acceleration. MNN-LLM supports KV-cache quantization, continuous batching, and speculative decoding. No specific hardware targets (CPU architecture) are named in the README beyond 'mobile' and 'IoT'.
**Chinese specificity:** MNN is Alibaba's proprietary inference engine, developed by its Taobao technology team and deployed across 30+ Alibaba apps (Taobao, Tmall, Youku, DingTalk). MNN-Pocket-0.3B was co-designed by Alibaba for Chinese/English instruction following and released under Apache 2.0.
**Western equivalent:** TensorFlow Lite/LiteRT (Google), ONNX Runtime (Microsoft), CoreML (Apple), MediaPipe (Google)
**Maturity:** Active (★ 11 on Gitee, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/alibaba/MNN
---
