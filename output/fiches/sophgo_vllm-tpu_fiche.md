---
## sophgo/vllm-tpu
**Type:** Framework
**Domain:** Edge AI
**Relevance score:** 43/100
**Problem solved:** Port vLLM large-language-model inference framework to run on Sophgo's SG2260 Tensor Processing Unit, enabling deployment of LLMs (Llama, Qwen, DeepSeek) with quantization and multi-chip support on Sophgo TPUs.
**How it works:** Fork of vLLM v0.11.0 adapted to execute on Sophgo SG2260 TPU hardware. Supports both C-model (CPU) and device (TPU) inference modes via Torch-TPU wheel packages; handles model weight reordering for quantized variants (w4a16, FP8, BF16, FP16). Deployment via Docker containers with runtime mapping to tpuv7 driver/runtime stack; supports multi-chip topologies via CHIP_MAP environment variable configuration. The README points to an FTP server at a private IP address (172.28.141.89) for the Docker image, the driver and the runtime, so the installation cannot be followed as written from outside Sophgo's network.
**Chinese specificity:** Sophgo (算能科技), a Beijing-based fabless chip designer, produces the SG2260 Tensor Processing Unit; this repository targets Sophgo's TPU-accelerated inference platform as the primary hardware target, integrating with Sophgo's proprietary tpuv7 driver and runtime ecosystem.
**Western equivalent:** TensorRT-LLM (NVIDIA), DeepSpeed-MII
**Maturity:** Experimental (★ 10, 1 forks, updated 2025-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/sophgo/vllm-tpu
---
