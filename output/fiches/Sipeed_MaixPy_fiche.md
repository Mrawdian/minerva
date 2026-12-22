---
## Sipeed/MaixPy
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 47/100
**Problem solved:** Provide a Python-based SDK for deploying computer-vision and AI inference on low-power edge devices (MaixCAM boards powered by Sophgo SG2002), bundled with training infrastructure (MaixHub) and an IDE (MaixVision) to reduce the barrier to prototyping embedded AI applications.
**How it works:** MaixPy is a Python framework with bindings to C/C++ libraries running on Sophgo SG2002 (featuring T-Head RISC-V CPU cores and an NPU). It exposes APIs for camera capture, display output, neural-network inference (via built-in model runtime), serial I/O, and audio processing. The core runtime is written in C/C++; Python wrappers sit atop. MaixHub is a companion cloud service for model training and compilation (.mud format). MaixVision is a desktop IDE for editing, running, and debugging MaixPy scripts on connected MaixCAM hardware.
**Chinese specificity:** Sipeed (矽速科技, Shenzhen) designed the MaixCAM hardware around Sophgo's SG2002 processor, which integrates T-Head RISC-V CPU cores and an NPU. MaixHub is the proprietary online training platform operated by Sipeed for model development and optimization.
**Western equivalent:** TensorFlow Lite (Google), PyTorch Mobile (Meta), ONNX Runtime (Microsoft)
**Maturity:** Active (★ 2 on Gitee, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Sipeed/MaixPy
---
