---
## bouffalolab/bouffalo_sdk
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Unifier le développement du firmware sur plusieurs familles de MCU sans fil RISC-V (BL602, BL702, BL616, BL618) sous un seul SDK, une base de code unique et une couche d'abstraction périphérique (LHAL), éliminant le besoin de maintenir séparément les référentiels bl_mcu_sdk et bl_iot_sdk.
**Comment ça marche :** Bouffalo SDK fournit un système de build unifié basé sur CMake avec menuconfig Kconfig, la chaîne d'outils GCC 14.3, et une couche d'abstraction matérielle (LHAL) qui expose GPIO, UART, SPI, I2C, DMA, ADC, USB, crypto AES/SHA/PKA et autres périphériques avec des API cohérentes sur tous les puces supportées. Il intègre FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP et WAMR ; les piles sans fil (Wi-Fi 4/6, Bluetooth/BLE, Zigbee, Thread, Matter) sont intégrées par puce. Toutes les cibles sont des MCU RISC-V (familles BL602, BL702, BL616, BL618 de Bouffalo Lab). Le flashage utilise Flash Cube (interface graphique et CLI) et le support du débogueur CKLink.
**Spécificité chinoise :** Bouffalo Lab (博流智能, Nanjing) est une entreprise chinoise fabless indépendante concevant des MCU sans fil RISC-V ; ce SDK cible sa gamme de produits complète (familles BL602/BL704/BL616/BL618) qui offrent Wi-Fi 4/6, BLE, Zigbee et Thread pour les applications IoT en Chine continentale et mondialement.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr (Linux Foundation)
**Maturité :** Actif (★ 148 sur Gitee, 72 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/bouffalolab/bouffalo_sdk
---
