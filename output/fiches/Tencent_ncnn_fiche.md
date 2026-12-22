---
## Tencent/ncnn [UPDATED]
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 82/100
**Problem solved:** Deploy deep learning models efficiently on mobile, embedded, and desktop devices without third-party runtime dependencies. Provides CPU and Vulkan GPU inference with minimal memory footprint and tools to convert PyTorch, ONNX, and Caffe models to an optimized ncnn format.
**How it works:** ncnn is a C++ inference engine with C and Python bindings. It includes pnnx, a model converter that accepts PyTorch, ONNX, and Caffe inputs and outputs ncnn's binary parameter/model format. The runtime supports ARM NEON optimizations for mobile processors, multi-core CPU scheduling, and optional Vulkan GPU acceleration. It handles fp16, int8 quantization, and custom layers, with direct memory-mapped model loading.
**Chinese specificity:** Developed by Tencent Youtu Lab (腾讯优图实验室), Tencent's computer vision research group. ncnn is deployed in Tencent's large-scale applications including WeChat, QQ, Qzone, and Pitu (天天P图), indicating integration into China's largest social and messaging ecosystem.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML
**Maturity:** Active (★ 308 on Gitee, 3 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Tencent/ncnn
---
