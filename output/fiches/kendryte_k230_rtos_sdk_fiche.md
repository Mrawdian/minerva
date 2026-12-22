---
## kendryte/k230_rtos_sdk
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 50/100
**Problem solved:** Provides a complete SDK and toolchain for building embedded applications on the K230 SoC (T-Head C908 RISC-V core with KPU accelerator) using RT-Smart RTOS, including daily-build and stable firmware images, build documentation, and a MicroPython integration layer for rapid prototyping.
**How it works:** The SDK is built around RT-Smart, a real-time microkernel OS, targeting the K230 SoC with dual T-Head C908 RISC-V cores and integrated KPU (neural processing unit). Development is supported via two compilation methods: Docker-based build environment (recommended for reproducibility) and native Ubuntu 20.04/22.04 LTS. The CanMV_K230 project provides MicroPython bindings to simplify hardware evaluation. Pre-built images are available from daily builds and stable releases; flashing is performed via dd (Linux) or vendor tools (Windows).
**Chinese specificity:** Canaan Inc. (嘉楠科技) develops the K230 SoC combining T-Head RISC-V cores with its own KPU accelerator for edge AI inference. The SDK is tightly coupled to RT-Smart, the Chinese RTOS from Shanghai, and integrates Canaan's nncase compiler ecosystem for the KPU.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 20, 20 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/kendryte/k230_rtos_sdk
---
