---
## paddlepaddle/paddle-lite
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 88/100
**Problem solved:** Deploy deep-learning inference models trained in PaddlePaddle to mobile, embedded, and edge devices with minimal footprint and latency. Supports multiple hardware accelerators (ARM CPU, NPU, XPU, QNN) and mobile platforms (Android, iOS) via a single inference runtime.
**How it works:** Paddle Lite is a C++/Java/Python inference engine that accepts PaddlePaddle model format (or converted models from Caffe, TensorFlow, PyTorch via X2Paddle tool). The opt command-line tool optimizes models via quantization, operator fusion, and kernel selection per target hardware. Runtime supports ARM CPU (32/64-bit), x86, OpenCL, Metal, and NPU backends including Huawei Kirin/Ascend, Kunlun XPU, and Qualcomm QNN. Official binaries available for Android, iOS, x86, and macOS; Docker-based cross-compilation supported.
**Chinese specificity:** Developed by Baidu as the successor to Paddle-Mobile. Explicitly targets Chinese NPU hardware including Huawei Kirin and Ascend, Kunlun XPU (from Kunlun), and Cambricon accelerators; integrates with Baidu's production ML ecosystem and model zoo.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Core ML Tools (Apple)
**Maturity:** Active (★ 171 on Gitee, 54 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/paddle-lite
---
