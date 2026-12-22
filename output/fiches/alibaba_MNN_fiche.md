---
## alibaba/MNN
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 60/100
**Problem solved:** Provide an on-device inference engine for deep learning models on mobile and embedded systems, with support for LLM and diffusion model deployment without cloud dependency. MNN optimizes memory footprint and latency for resource-constrained devices (smartphones, IoT hardware).
**How it works:** MNN is a C++ inference framework with multi-backend support (CPU, GPU, Qualcomm Hexagon DSP). The core engine includes model quantization (INT4/W4A16 QAT), operator fusion, and memory optimization. MNN-LLM wraps popular LLMs (Qwen, Baichuan, Zhipu, LLAMA) for on-device execution. MNN-Diffusion provides Stable Diffusion inference. The framework exposes C++ and Python APIs. MNN-Pocket-0.3B is a 300M-parameter instruction-following LM fine-tuned for mobile deployment, achieving 350 tok/s on iPhone.
**Chinese specificity:** Alibaba (Hangzhou) develops MNN for internal use across 30+ apps (Taobao, Tmall, Youku, DingTalk, Xianyu) covering 70+ scenarios. The framework targets both mainstream Android/iOS and Chinese LLMs (Qwen series, Baichuan).
**Western equivalent:** ONNX Runtime (Microsoft), MediaPipe
**Maturity:** Active (★ 11 on Gitee, 9 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/alibaba/MNN
---
