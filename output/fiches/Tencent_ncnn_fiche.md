---
## Tencent/ncnn
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 82/100
**Problem solved:** Deploy deep learning models efficiently on resource-constrained devices (mobile phones, embedded systems, edge devices) without third-party runtime dependencies. ncnn provides a lightweight inference engine optimized for CPU and Vulkan GPU execution with model conversion tools from PyTorch, ONNX, and Caffe.
**How it works:** ncnn is a C++ inference framework with C API and Python bindings. The core supports ARM NEON CPU optimization, multi-core scheduling, Vulkan GPU acceleration, int8/fp16 quantization, and explicit memory allocation. Model conversion pipeline uses pnnx (PyTorch to ncnn), onnx2ncnn, and caffe2ncnn converters. Supported platforms include Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, and Jetson (ARM and x86 targets). No BLAS or NNPACK dependencies required.
**Chinese specificity:** ncnn is maintained by Tencent Youtu Lab (腾讯优图实验室), Tencent's computer vision research group. The framework is deployed in production across multiple Tencent applications including WeChat (微信), QQ, and Pitu (天天P图), and targets mainstream ARM-based Android and iOS mobile devices widely used in China.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), PyTorch Mobile (Meta)
**Maturity:** Active (★ 308 on Gitee, 3 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Tencent/ncnn
---
