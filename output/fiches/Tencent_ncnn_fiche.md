---
## Tencent/ncnn [MODIFIÉ]
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 82/100
**Problem solved:** Deploy deep learning models (PyTorch, ONNX, Caffe) to mobile, embedded, and edge devices with minimal footprint and no external runtime dependencies. Provides efficient CPU inference on ARM processors and GPU acceleration via Vulkan.
**How it works:** Pure C++ inference engine with C API and Python bindings. Includes pnnx converter for PyTorch/ONNX model import and ncnnoptimize for quantization (int8, fp16) and graph optimization. CPU backend with ARM NEON optimizations and multi-core scheduling; optional Vulkan GPU backend. Supports direct memory mapping of .param and .bin model files. Targets Linux, Windows, macOS, Android, iOS, WebAssembly, HarmonyOS, Raspberry Pi, Jetson, and other embedded platforms.
**Chinese specificity:** Developed by Tencent's TuGraph Lab; deployed in production Tencent applications (WeChat, QQ, QZone, Pitu). No dependency on specific Chinese chipset vendors; targets standard ARM and Vulkan-capable hardware.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft/Facebook), MobileNet/PyTorch Mobile (Facebook)
**Maturity:** Active (★ 308, 3 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Tencent/ncnn
---
