---
## paddlepaddle/paddle-lite
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 88/100
**Problem solved:** Deploy deep-learning inference models from PaddlePaddle framework onto mobile, embedded, and edge devices with optimized performance. Provides model quantization, kernel fusion, and cross-platform runtime targeting phones (Android/iOS), servers (x86/Linux), and NPUs (Huawei Kirin/Ascend, Qualcomm QNN, Kunlun XPU).
**How it works:** Paddle Lite is a C++/Java/Python inference engine that accepts PaddlePaddle-format models (or converts from Caffe/TensorFlow/PyTorch via X2Paddle tool). The opt tool performs static model optimization: quantization, operator-level fusion, and backend selection. Deployment targets span ARM CPU (Cortex-A/M), x86-64, Android/iOS, and vendor-specific NPU drivers (Huawei, Qualcomm, Kunlun). Prebuilt binaries and Docker-based source compilation are provided.
**Chinese specificity:** Paddle Lite is Baidu's inference engine for PaddlePaddle (飞桨), Baidu's open-source deep-learning framework. It explicitly integrates Huawei Kirin and Ascend NPUs, Qualcomm QNN, and Kunlun XPU (昆仑芯), targeting Chinese edge-computing hardware ecosystems.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), PyTorch Mobile (Meta)
**Maturity:** Active (★ 171 on Gitee, 54 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/paddle-lite
---
