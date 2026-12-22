---
## rtthread/smart-build
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Build kernel, rootfs and bootloader for RT-Thread (睿赛德科技) RTOS on ARM and other architectures using OpenEmbedded's layer-based recipe system and Bitbake.
**How it works:** meta-smart is an OpenEmbedded layer that extends openembedded-core with RT-Thread-specific recipes. Build flow orchestrated by Bitbake: downloads a GCC cross-toolchain, compiles busybox for the rootfs (ext4.img), then builds the RT-Thread kernel (rtthread.bin). Supports multiple machines (qemuarm64 and others) via machine definitions. Provided in both native Ubuntu 22.04 and Docker (Ubuntu 24.04) environments; uses Python (scons, kconfiglib) alongside Bash/Bitbake.
**Chinese specificity:** RT-Thread is a Shanghai-based open-source RTOS (Apache-2.0) with broad ARM and RISC-V support. This build layer enables binary distribution of RT-Thread firmware via the industry-standard Yocto/OpenEmbedded tooling, targeting any SoC that RT-Thread supports (including GigaDevice GD32, WCH CH32, HPMicro, and Allwinner boards).
**Western equivalent:** Yocto/OpenEmbedded, Zephyr's west build system
**Maturity:** Experimental (updated 2025-08)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/rtthread/smart-build
---
