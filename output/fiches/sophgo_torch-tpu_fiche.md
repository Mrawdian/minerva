---
## sophgo/torch-tpu
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 36/100
**Problem solved:** Enable PyTorch models to run inference on Sophgo TPU devices (BM1684/BM1684X/BM1688/SG2260 series) via a PyTorch extension supporting both JIT and eager execution modes, with integration for distributed training frameworks like DeepSpeed and Megatron.
**How it works:** Torch-TPU is a PyTorch extension (C++ backend) that maps PyTorch operations to Sophgo TPU hardware. The runtime includes a JIT compiler mode (SG2260 only) and eager execution path; it integrates with DeepSpeed Zero Stage 1/2 and Megatron tensor parallelism for training large models like Qwen2. Build depends on tpuv7-runtime, TPU1686 firmware, and tpu-train repositories; deployment via pip-installable wheels inside a Docker container. Target hardware is Sophgo SG2260 and legacy BM1686 TPUs.
**Chinese specificity:** Sophgo (算能科技), a Shanghai-based fabless chip company, manufactures the BM1684/BM1684X/BM1688 and SG-series TPU/vision SoCs. This extension targets Sophgo's inference and training TPU lines, enabling PyTorch workloads on Sophgo silicon.
**Western equivalent:** PyTorch Neuron (AWS Trainium/Inferentia), TensorRT (NVIDIA), TVM (Apache), Intel OpenVINO
**Maturity:** Experimental (★ 14, updated 2026-01)
**Language:** English
**GitHub:** https://github.com/sophgo/torch-tpu
---
