---
## ByteDance/coap
**Type:** Library
**Domain:** Edge AI
**Relevance score:** 51/100
**Problem solved:** COAP reduces memory consumption and training time during gradient-based optimization by projecting gradient updates into a low-rank subspace, while maintaining or improving convergence on vision, language, and multimodal models.
**How it works:** COAP is a PyTorch-based training optimizer library providing drop-in replacements for AdamW and Adafactor. The method uses correlation-aware gradient projection with configurable rank ratios for matrix and CNN layers, an update interval parameter, and a reprojection factor. It is implemented in Python and integrates with standard PyTorch training loops; examples are provided for DDPM, ControlNet-SDXL, and LLAMA model training.
**Chinese specificity:** ByteDance (Beijing) is a large Chinese internet company. The repository targets no specific Chinese hardware or chipset; it is a general-purpose training optimization method for language and vision models trainable in PyTorch.
**Western equivalent:** PyTorch Gradient Compression techniques (Facebook/Meta), FSDP memory optimization (Meta), DeepSpeed (Microsoft)
**Maturity:** Experimental (updated 2025-03)
**Language:** English
**Gitee:** https://gitee.com/ByteDance/coap
---
