---
## alibaba/MNN [UPDATED]
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Deploy deep learning models for inference and training on mobile devices, embedded systems, and IoT hardware with minimal memory and power consumption. MNN provides an on-device inference engine that avoids cloud round-trips for latency-sensitive tasks like real-time video processing, image search, and recommendation systems.
**How it works:** MNN is a C++ inference framework with multi-backend support (CPU, GPU, NPU, Hexagon DSP). It includes MNN-LLM for language model deployment (supports Qwen, Baichuan, Zhipu, Llama), MNN-Diffusion for stable diffusion inference, and model quantization tools (INT4 QAT mentioned for 300M-param models achieving 350 tok/s on ARM devices). The codebase supports Android, iOS, and embedded Linux targets. MNN-Pocket-0.3B is a 300M-parameter instruction-following model optimized for mobile: INT4 quantized binary occupies 173 MB and runs on iPhone.
**Chinese specificity:** MNN is Alibaba's proprietary inference engine, deployed across 30+ Alibaba apps (Taobao, Tmall, Youku, DingTalk, Xianyu) covering 70+ scenarios including live-stream, short-video, and recommendation systems. The framework integrates with Chinese LLM models (Qwen, Baichuan, Zhipu) and includes apps like MNN TaoAvatar for offline multimodal AI with Chinese ASR/TTS.
**Western equivalent:** ONNX Runtime (Microsoft), MediaPipe
**Maturity:** Active (★ 11 on Gitee, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/alibaba/MNN
---
