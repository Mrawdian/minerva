---
## Tencent/ncnn [UPDATED]
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 82/100
**Problem solved:** Deploy deep learning models efficiently on mobile, embedded, and desktop devices without third-party runtime dependencies. Provides fast CPU and Vulkan GPU inference with model conversion from PyTorch, ONNX, and Caffe formats.
**How it works:** ncnn is a C++ inference engine with C and Python APIs, optimized for ARM NEON CPU inference and Vulkan GPU acceleration. It includes pnnx, a model converter that accepts PyTorch, ONNX, and Caffe formats and outputs ncnn's param/bin files. The framework supports fp16 and int8 quantization, multi-input/multi-output graphs, and direct memory-mapped model loading. Builds on Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, Jetson, and other embedded targets.
**Chinese specificity:** ncnn is maintained by Tencent Youtu Lab (腾讯优图实验室), Tencent's computer vision research group headquartered in Shenzhen. The framework is deployed in several large Tencent consumer applications: QQ, WeChat, Qzone, and Pitu (天天P图).
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML
**Maturity:** Active (★ 308 on Gitee, 3 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Tencent/ncnn
---
