---
## rtthread/smart-build
**Type:** Board Support Package
**Domain:** Embedded
**Relevance score:** 61/100
**Problem solved:** Build system to compile RT-Thread kernel, rootfs (via Busybox), and bootloader for RT-Thread 'smart' using OpenEmbedded/Bitbake as the meta-layer, targeting emulated and real ARM64 platforms.
**How it works:** meta-smart is an OpenEmbedded layer that depends on openembedded-core and bitbake. The build flow downloads a smart-gcc cross-toolchain (deployed to build/toolchain/), compiles Busybox into an ext4.img rootfs, then compiles the RT-Thread kernel producing rtthread.bin. Environment setup via source smart-env; builds target qemuarm64 and other ARM64 machines. Docker containers (Ubuntu 24.04) are provided to isolate the build environment. Languages: shell scripts, Python (kconfiglib, scons); Bitbake recipes drive the compilation.
**Chinese specificity:** RT-Thread (睿赛德科技, Shanghai) is the RTOS being built; this repository is RT-Thread's official build infrastructure, hosted on the RT-Thread Gitee organization mirror.
**Western equivalent:** Yocto/OpenEmbedded (Linux Foundation) with vendor BSP layers, Buildroot (open-source, used by many embedded vendors)
**Maturity:** Experimental (updated 2025-08)
**Language:** Bilingual CN-EN
**Gitee:** https://gitee.com/rtthread/smart-build
---
