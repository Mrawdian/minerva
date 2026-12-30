---
## kendryte/nncase
**Type:** Tool
**Domain:** Edge AI
**Relevance score:** 81/100
**Problem solved:** Compile deep learning models into optimized code for Canaan's KPU neural accelerators (K210, K510, K230), abstracting the accelerator-specific instruction set and memory constraints from the model developer.
**How it works:** nncase is a neural network compiler that accepts trained models (TFLite, Caffe, ONNX), performs graph optimization and quantization, and generates KPU-executable binaries. It is written mostly in C#, with C++ and a Python API. It supports K230 (T-Head C908 cores with KPU); K210 and K510 are covered by the 1.0 release branch. Installation is through pip: the K230 and K510 parts are not open source, so building the repository from source does not give a compiler for those chips. A Python API and Jupyter-based examples are provided for model compilation workflows.
**Chinese specificity:** nncase is maintained by Canaan Inc. (嘉楠科技), which designs the K210 and K230 edge-AI SoCs. The compiler targets Canaan's proprietary KPU accelerator (embedded in both K210 and K230), making it the native model deployment path for these Kendryte-branded chips used in Chinese computer vision and AI edge applications.
**Western equivalent:** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Apache TVM (Apache Software Foundation)
**Maturity:** Stable (★ 907, 212 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/kendryte/nncase
---
