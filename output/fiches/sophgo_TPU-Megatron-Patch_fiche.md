---
## sophgo/TPU-Megatron-Patch
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 53/100
**Problem solved:** Enable efficient distributed training of large language models (LLMs) and visual language models (VLMs) on Sophgo TPU hardware by adapting the Megatron-LM framework, reducing training time compared to standard deep-learning frameworks on TPU accelerators.
**How it works:** TPU-Megatron-Patch is a training toolkit that wraps Megatron-LM (Meta's distributed training framework) with optimizations for Sophgo's BM168x and SG200x TPU/vision SoCs. Written in Python, it depends on torch_tpu (Sophgo's PyTorch TPU backend) and Megatron-LM submodule. Currently supports Qwen2-7B fine-tuning on Sophgo TPUs via Docker containers; built on Alibaba's Pai-Megatron-Patch as upstream base.
**Chinese specificity:** Sophgo is a Shanghai-based fabless chip company that manufactures BM1684/BM1684X/BM1688 inference TPUs and CV180x/CV181x/SG200x vision SoCs with T-Head C906 RISC-V or ARM Cortex-A cores. This toolkit directly targets Sophgo's TPU hardware for model training acceleration.
**Western equivalent:** Megatron-LM (Meta), DeepSpeed (Microsoft), NVidia NeMo
**Maturity:** Experimental (updated 2024-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/TPU-Megatron-Patch
---
