---
## bouffalolab/bouffalo_sdk
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Unifier le développement du firmware sur quatre familles de microcontrôleurs sans fil RISC-V Bouffalo Lab (BL602, BL702, BL616, BL618) en fusionnant les référentiels bl_mcu_sdk et bl_iot_sdk séparés en un seul arbre source avec HAL, système de compilation et middleware cohérents. Élimine le besoin de maintenir et porter le code sur plusieurs SDK séparés.
**Comment ça marche :** Système de compilation basé sur CMake (backend Make ou Ninja) pour les MCU RISC-V utilisant la chaîne d'outils GCC 14.3. LHAL (Couche d'abstraction matériel Bouffalo) fournit des pilotes périphériques unifiés (GPIO, UART, SPI, I2C, DMA, ADC, USB, AES, SHA, TRNG, PKA) sur toutes les puces. Inclut FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP, WAMR (WebAssembly). Piles sans fil : Wi-Fi 4/6, BLE, Bluetooth, Zigbee, Thread, Matter. Menuconfig Kconfig pour la sélection des fonctionnalités. Cibles supportées : BL602 (Wi-Fi 4 + BLE), BL702/BL702L/BL704L (Zigbee + Thread), BL616/BL616CL (Wi-Fi 6 + BLE + Zigbee), BL618M/BL618DG (multi-cœur).
**Spécificité chinoise :** Bouffalo Lab (博流智能, Nanjing) est une société fabless indépendante concevant des microcontrôleurs sans fil RISC-V pour les applications IoT et embarquées. Ce SDK couvre toutes les familles de puces Bouffalo Lab actuelles et constitue un atout clé pour l'écosystème chinois des MCU IoT.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Zephyr RTOS (Linux Foundation)
**Maturité :** Actif (★ 148 sur Gitee, 72 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/bouffalolab/bouffalo_sdk
---
