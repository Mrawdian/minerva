---
## paddlepaddle/paddle-lite
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 88/100
**Problem solved:** Deploy deep-learning inference models trained in PaddlePaddle to mobile, embedded, and edge devices with optimized performance. Provides model quantization, kernel fusion, and cross-platform runtime targeting phones, edge accelerators (Huawei Kirin/Ascend NPU, Qualcomm QNN), and CPU backends.
**How it works:** Paddle Lite is a C++/Java/Python inference engine. The pipeline: convert PaddlePaddle models (or use X2Paddle to import from Caffe/TensorFlow/PyTorch), optimize via the `opt` tool (quantization, subgraph fusion, kernel selection), then deploy using precompiled libraries or source build (Docker-based for reproducibility). Supports ARM (Cortex-A/M), x86, and specialized accelerators (Huawei Kirin/Ascend, Qualcomm QNN, Kunlun XPU, Cambricon). Backends include CPU, OpenCL, Metal, and NPU-specific runtimes.
**Chinese specificity:** Developed by Baidu as the successor to Paddle-Mobile. Explicitly targets Chinese chip ecosystems: Huawei Kirin and Ascend NPU, Kunlun XPU (Kunlun chip), and Cambricon (寒武纪) accelerators.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML (Apple)
**Maturity:** Active (★ 171 on Gitee, 54 forks, updated 2026-10)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/paddlepaddle/paddle-lite
---
