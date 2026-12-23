---
## bouffalolab/bouffalo_sdk [MODIFIÉ]
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Unifier le développement du micrologiciel sur quatre familles de microcontrôleurs sans fil RISC-V de Bouffalo Lab (BL602, BL702, BL616, BL618) sous un seul SDK, système de compilation et couche d'abstraction matérielle (LHAL), éliminant la fragmentation entre l'ancien bl_mcu_sdk et bl_iot_sdk.
**Comment ça marche :** BouffaloSDK est un framework de compilation basé sur CMake destiné aux microcontrôleurs RISC-V de Bouffalo Lab (BL602/BL702/BL702L/BL704L/BL616/BL618). Il fournit une API de pilote périphérique unifiée (LHAL) couvrant GPIO, UART, SPI, I2C, DMA, ADC, USB et accélérateurs cryptographiques ; inclut FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP et WAMR ; prend en charge les piles sans fil pour Wi-Fi 4, Wi-Fi 6, Bluetooth, BLE, Zigbee, Thread et Matter. La compilation utilise la chaîne d'outils GCC 14.3 et menuconfig Kconfig ; programmation via Flash Cube CLI/GUI et débogueur CKLink.
**Spécificité chinoise :** Bouffalo Lab (博流智能, Nanjing) est une société fabless indépendante concevant des microcontrôleurs sans fil RISC-V. Le SDK cible les familles BL602 de Bouffalo (Wi-Fi 4 + BLE), BL702/BL704/BL706 (Zigbee + BLE) et BL616/BL618 (Wi-Fi 6 + BLE + Zigbee + multi-cœur), avec prise en charge native des protocoles sans fil chinois (Zigbee, Thread, Matter).
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Stable (★ 520, 193 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/bouffalo_sdk
---
