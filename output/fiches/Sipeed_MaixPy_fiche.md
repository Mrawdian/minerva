---
## Sipeed/MaixPy
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 47/100
**Problem solved:** Provide a Python-based programming interface for edge AI vision on resource-constrained embedded systems (MaixCAM boards with K210/v831/newer SoCs), bundled with model training (MaixHub) and an IDE (MaixVision) to reduce development friction from training to deployment.
**How it works:** MaixPy is a Python framework wrapping C/C++ bindings for Sipeed's MaixCAM hardware (K210, v831, MaixCAM2 with unspecified SoC). Core modules expose camera, display, UART, neural network inference (via .mud model format), and audio processing. The project includes MaixVision IDE (desktop workstation), MaixHub cloud training service, and a parallel C/C++ SDK with identical APIs. Hardware targets are Sipeed's proprietary boards; standard protocols used are UART for serial communication.
**Chinese specificity:** Developed by Sipeed, a Chinese semiconductor ecosystem company specializing in RISC-V and edge AI hardware design. MaixCAM boards use Kendryte K210 (RISC-V NPU) and v831 (older generation); newer variants use unspecified SoCs. MaixHub integrates with Sipeed's training infrastructure. No integration with WeChat, Alipay, or Baidu Cloud is mentioned; focus is on hardware verticalization rather than cloud service integration.
**Western equivalent:** OpenMV (ARM Cortex-M), Edge Impulse SDK (generic embedded ML), TensorFlow Lite Micro (TensorFlow Foundation) — though MaixPy differentiates by coupling a proprietary hardware platform, cloud training service, and IDE.
**Maturity:** Active (★ 2, updated 2026-12)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/Sipeed/MaixPy
---
