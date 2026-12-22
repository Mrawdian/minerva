---
## EspressifSystems/esp-at
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 73/100
**Problème résolu :** Fournir une interface de commande AT standardisée pour intégrer les SoCs Wi-Fi et Bluetooth d'Espressif (ESP32, ESP32-C3, ESP32-C6, etc.) en tant que modules de connectivité sans fil dans des systèmes hôtes avec un développement de firmware minimal. Abstrait le contrôle radio bas niveau derrière des protocoles de commande-réponse série simples pour les MCUs connectés par UART et les appareils Linux embarqués.
**Comment ça marche :** ESP-AT est une structure d'application en couche au-dessus d'ESP-IDF (le SDK officiel d'Espressif) qui expose les fonctionnalités Wi-Fi, Bluetooth et TCP/IP via des commandes AT de style Hayes. Le firmware s'exécute sur le SoC cible (double cœur Xtensa LX6 sur ESP32, cœur unique RISC-V sur ESP32-C3/C6, etc.) et communique avec un MCU hôte ou un système embarqué via UART. Il fournit l'analyse intégrée de commandes AT, les gestionnaires de protocoles pour les normes courantes (HTTP, MQTT, TCP/UDP) et la prise en charge des commandes personnalisées définies par l'utilisateur. Les cibles de développement sont Windows, Linux et macOS ; les binaires précompilés et les sources sont disponibles.
**Spécificité chinoise :** Espressif Systems (Shanghai, sans fonderie) conçoit les SoCs cibles : ESP32 (double cœur Xtensa, Wi-Fi 4, Bluetooth 4.2), ESP32-S2 (cœur unique Xtensa, Wi-Fi 4), ESP32-C3/C6 (RISC-V, Wi-Fi 4 ou Wi-Fi 6, Bluetooth 5 LE, certains avec 802.15.4). La structure est maintenue par l'équipe officielle esp-at d'Espressif et mirrorée sur Gitee en tant que référentiel domestique.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor) pour nRF5x/nRF9x (Nordic Semiconductor), STM32Cube pour STM32 (STMicroelectronics), TI-RTOS ou SimpleLink pour les MCUs sans fil TI
**Maturité :** Actif (★ 51 sur Gitee, 4 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-at
---
