---
## rtthread/smart-build
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Provide a build framework (OpenEmbedded layer) to cross-compile the RT-Thread RTOS kernel, bootloader, and root filesystem (via Busybox) for multiple ARM and ARM64 target boards, using Bitbake as the build orchestrator.
**How it works:** meta-smart is an OpenEmbedded layer that depends on openembedded-core and bitbake. The build flow downloads a smart-gcc cross-toolchain, compiles busybox to generate ext4.img rootfs, and then compiles the RT-Thread kernel to produce rtthread.bin. Supported targets include qemuarm64 and other ARM/ARM64 boards. Build configuration is managed via shell environment scripts and bitbake recipes. A Docker container (Ubuntu 24.04) is provided to standardize the host compilation environment.
**Chinese specificity:** RT-Thread (睿赛德科技, Shanghai Real-Thread) is a Chinese open-source RTOS; this repository is the official build layer for compiling RT-Thread kernels for embedded targets. The project integrates the RT-Thread kernel with standard Open Embedded tooling to support rapid cross-compilation workflows.
**Western equivalent:** Yocto/OpenEmbedded layers for other RTOSes (e.g, Zephyr layer in Zephyr SDK (Linux Foundation)) (Linux Foundation), Poky (Yocto Project), buildroot for Linux embedded systems (Linux kernel community)
**Maturity:** Experimental (updated 2025-08)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/rtthread/smart-build
---
