---
## sophgo/torch-tpu
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 36/100
**Problem solved:** Execute PyTorch models on Sophgo TPU devices (SG2260, TPU1686) with support for distributed training via Megatron tensor parallelism and DeepSpeed. Provides JIT and eager execution modes to bridge PyTorch workflows with Sophgo accelerators.
**How it works:** Torch-TPU is a PyTorch extension (C++ + Python) that interfaces with Sophgo TPU runtime libraries (tpuv7-runtime, TPU1686 firmware). It supports model deployment in both JIT and eager modes, integrates with DeepSpeed Zero Stage 1/2 for distributed training with CPU offloading, and Megatron tensor parallelism for large models. The build system uses CMake and requires Docker for environment isolation; development involves rebuilding C++ extensions and firmware when kernel code changes.
**Chinese specificity:** Sophgo (Beijing fabless chip company) designs the TPU devices (SG2260, TPU1686 inference accelerators) for which this extension is built. The repository targets Sophgo's proprietary TPU architecture and relies on Sophgo-supplied runtime libraries and firmware.
**Western equivalent:** None — no non-Chinese counterpart identified
**Maturity:** Experimental (★ 14, updated 2026-01)
**Language:** English
**GitHub:** https://github.com/sophgo/torch-tpu
---
