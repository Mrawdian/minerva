---
## sophgo/torch-tpu
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 36/100
**Problem solved:** Enable PyTorch models to run on Sophgo TPU accelerators by providing a PyTorch extension with JIT and eager execution modes, supporting distributed training via DeepSpeed and Megatron on TPU hardware.
**How it works:** Torch-TPU is a PyTorch C++ extension that wraps Sophgo TPU runtime APIs. It supports both JIT and eager execution modes for model inference and training. The project integrates with DeepSpeed (Zero Stage 1/2 with CPU offloading) and Megatron tensor parallelism for distributed workloads on SG2260 and TPU1686 accelerators. Development requires building C++ extension code alongside TPU firmware kernels; deployment via pip-installable wheel.
**Chinese specificity:** Sophgo (算能科技), a Beijing-headquartered fabless fabless chip company, designs TPU inference accelerators (BM1684/BM1684X/BM1688 series) and SG2260 server SoCs. This repository targets Sophgo's proprietary TPU instruction set and runtime stack, enabling model execution on Sophgo's AI accelerators.
**Western equivalent:** PyTorch CUDA backend (NVIDIA), Intel Extension for PyTorch (Intel), Habana Synapse (Habana Labs)
**Maturity:** Experimental (★ 14, updated 2026-01)
**Language:** English
**GitHub:** https://github.com/sophgo/torch-tpu
---
