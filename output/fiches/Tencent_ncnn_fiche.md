---
## Tencent/ncnn
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 82/100
**Problem solved:** Deploy deep learning models efficiently on mobile, embedded, and desktop devices without third-party runtime dependencies. Provides CPU and GPU inference with minimal memory footprint and tools to convert PyTorch, ONNX, and Caffe models to an optimized ncnn format.
**How it works:** ncnn is a C++ inference engine with C and Python APIs, targeting ARM NEON (mobile), multi-core CPUs, and Vulkan GPU backends. It includes pnnx, a model converter that accepts PyTorch, ONNX, and Caffe inputs and outputs ncnn's binary .param and .bin formats. The framework supports fp16 storage, int8 quantization, multi-input/output graphs, and direct memory-mapped model loading. Builds are provided for Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, Jetson, and embedded targets.
**Chinese specificity:** ncnn is Tencent Youtu Lab's (优图实验室) first open-source project and is deployed in Tencent consumer applications including QQ, Qzone, WeChat, and Pitu (天天 P 图). It was designed specifically for mobile inference on Chinese smartphone ecosystems and is integrated into Tencent's ecosystem.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML (Apple)
**Maturity:** Active (★ 308 on Gitee, 3 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Tencent/ncnn
---
