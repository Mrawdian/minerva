---
## kendryte/k230_rtos_sdk
**Type:** Framework
**Domain:** Embedded
**Relevance score:** 50/100
**Problem solved:** Provides a complete SDK and build environment for K230 RISC-V SoCs running RT-Smart RTOS, eliminating the need to assemble tools and documentation separately. Enables MicroPython rapid prototyping on K230 boards via CanMV_K230 integration.
**How it works:** The SDK is built on the K230 chip (dual T-Head C908 cores, RISC-V) and the RT-Smart real-time operating system. Development artifacts include pre-built daily and stable firmware images in gzip format, available from Canaan's download server and developer portal. Build can occur inside a Docker container (recommended for isolation) or on bare Ubuntu 20.04/22.04 LTS. Firmware flashing uses `dd` on Linux or vendor-supplied Windows tools; documentation references custom firmware compilation via a separate BUILD guide.
**Chinese specificity:** Canaan Inc. (嘉楠科技) develops the K230 edge-AI RISC-V SoC with KPU accelerator for on-device inference; this SDK is the official Canaan framework for that chip family. The CanMV_K230 reference application demonstrates MicroPython on K230, linking the board to Canaan's model compiler (nncase) for quantized inference on the KPU.
**Western equivalent:** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturity:** Active (★ 20, 20 forks, updated 2026-12)
**Language:** Bilingual CN-EN
**GitHub:** https://github.com/kendryte/k230_rtos_sdk
---
