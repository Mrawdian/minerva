---
## bouffalolab/bouffalo_sdk [MODIFIÉ]
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 66/100
**Problème résolu :** Unifier le développement du firmware pour une famille de MCU wireless RISC-V Bouffalo (BL602, BL702, BL616, BL618) sous un seul SDK, système de compilation et couche d'abstraction périphérique au lieu de maintenir des dépôts bl_mcu_sdk et bl_iot_sdk séparés.
**Comment ça marche :** Bouffalo SDK est un système de compilation unifié basé sur CMake qui consolide la compilation du firmware pour quatre familles de puces Bouffalo. Il fournit LHAL (une couche d'abstraction matérielle avec des API GPIO, UART, SPI, I2C, DMA, ADC, USB et périphériques cryptographiques communs), intègre FreeRTOS et lwIP, et inclut des piles radio pour Wi-Fi 4, Wi-Fi 6, Bluetooth, BLE, Zigbee, Thread et Matter. La chaîne d'outils est GCC 14.3 pour les cibles RISC-V ; le flashage est géré par Flash Cube et le support du débogueur CKLink.
**Spécificité chinoise :** Bouffalo Lab (博流智能, Nanjing) est une entreprise fabless indépendante concevant des MCU wireless RISC-V ; ce SDK supporte toutes les séries de puces Bouffalo (BL602, BL702, BL616, BL618) qui associent Bluetooth, Zigbee, Thread et connectivité Wi-Fi pour les applications IoT chinoises.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics)
**Maturité :** Stable (★ 521, 193 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/bouffalolab/bouffalo_sdk
---
