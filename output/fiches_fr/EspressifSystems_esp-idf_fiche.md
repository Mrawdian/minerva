---
## EspressifSystems/esp-idf
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 89/100
**Problème résolu :** Fournit un SDK intégré et un système de compilation pour développer des micrologiciels sur les SoCs de la famille ESP32 d'Espressif. Abstrait l'accès aux registres spécifiques du matériel, les pilotes de périphériques et l'ordonnancement du RTOS derrière une API C unifiée et une chaîne d'outils de compilation.
**Comment ça marche :** ESP-IDF est un framework de compilation basé sur CMake, écrit en Python et C, pour compiler des applications ciblant les SoCs Espressif (ESP32, ESP32-S2, ESP32-S3, ESP32-C3, ESP32-C6, ESP32-H2, ESP32-P4). Il intègre FreeRTOS en tant que noyau, des bibliothèques de pilotes pour Wi-Fi, Bluetooth, GPIO, SPI, UART et autres périphériques, ainsi que des outils de développement (esptool.py pour la programmation). Systèmes d'exploitation hôtes supportés : Windows, Linux, macOS. Les applications sont écrites en C/C++ et configurées via des menus basés sur Kconfig.
**Spécificité chinoise :** ESP-IDF est maintenu par Espressif Systems (Shanghai, concepteur de puces sans fonderie). Il cible les SoCs propriétaires Xtensa et RISC-V d'Espressif, qui intègrent Wi-Fi 4/6, Bluetooth LE et des périphériques basse consommation pour l'IoT et les déploiements informatique en périphérie.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi), Arduino core (Arduino)
**Maturité :** Stable (★ 900 sur Gitee, 397 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-idf
---
