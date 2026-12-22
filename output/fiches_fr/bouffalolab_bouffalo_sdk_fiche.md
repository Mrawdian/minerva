---
## bouffalolab/bouffalo_sdk
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Unifier le développement du firmware sur quatre familles de MCU RISC-V Bouffalo Lab indépendantes (BL602, BL702, BL616, BL618) en fusionnant les bl_mcu_sdk et bl_iot_sdk séparés dans un arborescence source unique avec système de compilation commun, API de pilote périphérique (LHAL) et piles sans fil.
**Comment ça marche :** Système de compilation basé sur CMake (backend Make ou Ninja) avec menuconfig Kconfig, chaîne d'outils GCC 14.3 ciblant les MCU RISC-V. Fournit une couche d'abstraction matérielle (LHAL) unifiant GPIO, UART, SPI, I2C, DMA, ADC, USB, crypto AES/SHA/PKA et médias (MJPEG/caméra) sur les variantes de puces. Inclut FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP et WAMR (WebAssembly) comme intergiciels ; les piles sans fil (Wi-Fi 4/6, BLE, Zigbee, Thread, Matter) sont intégrées ou sélectionnables par puce. Chaîne d'outils unique supportant Windows, Linux, macOS.
**Spécificité chinoise :** Bouffalo Lab (Nanjing, fabless indépendant) conçoit des MCU sans fil RISC-V ; ce SDK couvre les familles BL602/BL702/BL616/BL618 avec support natif des protocoles Matter, Zigbee et Thread. BL618M/BL618DG est un SoC multi-cœur ; le SDK inclut la sélection de noyau T-Head RISC-V via le paramètre CPU_ID.
**Équivalent occidental :** Zephyr (Linux Foundation), nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 148 sur Gitee, 72 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/bouffalolab/bouffalo_sdk
---
