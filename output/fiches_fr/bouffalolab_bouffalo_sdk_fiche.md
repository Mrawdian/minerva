---
## bouffalolab/bouffalo_sdk [MODIFIÉ]
**Type :** Board Support Package
**Domaine :** Embarqué / Edge AI
**Score de pertinence :** 66/100
**Problème résolu :** Unifier les compilations de firmware pour les familles MCU hétérogènes de Bouffalo Lab (BL602, BL702, BL616, BL618) sous un seul SDK, éliminant la fragmentation entre les bases de code bl_mcu_sdk et bl_iot_sdk séparées et fournissant une couche d'abstraction périphérique cohérente (LHAL) sur les puces avec différentes architectures de cœur et capacités sans fil.
**Comment ça marche :** Le SDK consolide l'infrastructure de compilation basée sur CMake, la chaîne d'outils GCC 14.3 et la couche d'abstraction périphérique LHAL pour exposer GPIO, UART, SPI, I2C, DMA, ADC, USB, AES, SHA, PKA et autres interfaces matérielles avec des API uniformes. Il intègre FreeRTOS, lwIP, mbedTLS, LVGL 8/9, CherryUSB, FatFS, LittleFS, OpenAMP et WAMR comme middleware intégré. Les piles sans fil (Wi-Fi 4, Wi-Fi 6, BLE, Bluetooth, Zigbee, Thread, Matter) sont compilées conditionnellement par cible de puce en utilisant Kconfig menuconfig. Le flashage via Flash Cube CLI/GUI et le débogage via CKLink sont inclus.
**Spécificité chinoise :** Bouffalo Lab est un fabricant de semiconducteurs chinois conçoit des puces IoT et MCU (familles BL602, BL702, BL616, BL618) ; ceci est leur SDK unifié officiel couvrant leur gamme de produits. Aucune conformité spécifique aux normes chinoises ou intégration avec les plateformes cloud chinoises n'est documentée.
**Équivalent occidental :** Zephyr (Linux Foundation), écosystème FreeRTOS avec couches HAL spécifiques au fournisseur (NXP MCUXpresso, STM32CubeMX), Espressif ESP-IDF
**Maturité :** Actif (★ 148, 72 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/bouffalolab/bouffalo_sdk
---
