---
## paddlepaddle/paddle-lite
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 88/100
**Problem solved:** Deploy deep learning models trained in PaddlePaddle to mobile, embedded, and edge devices with optimized inference performance. Provides model format conversion from frameworks like Caffe, TensorFlow, PyTorch via X2Paddle, and applies quantization, kernel fusion, and operator optimization to reduce model size and latency.
**How it works:** Paddle Lite is an inference engine written in C++ with a modular architecture supporting multiple backends: ARM CPU, x86, OpenCL, Metal, and NPU backends (Huawei Kirin/Ascend, Qualcomm QNN, Kunlun XPU, Cambricon). The opt tool performs model optimization and operator coverage analysis. It exposes C++, Java, and Python APIs. Models are prepared via PaddlePaddle's save_inference_model API, converted using X2Paddle if needed, then optimized through opt before runtime deployment via precompiled libraries or Docker-based source compilation.
**Chinese specificity:** Developed by Baidu as the successor to Paddle-Mobile within the PaddlePaddle ecosystem. Integration with Huawei Kirin/Ascend NPUs and Kunlun XPU (Chinese chipset accelerators) reflects focus on Chinese hardware platforms; widely deployed in Baidu's internal services and by Chinese enterprises.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Linux Foundation/Meta), MediaPipe (Google), CoreML (Apple)
**Maturity:** Active (★ 171, 54 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/paddle-lite
---
