---
## EspressifSystems/esp-idf
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 89/100
**Problème résolu :** Fournit un framework de développement pour construire le firmware sur les SoCs Espressif ESP32 et ESP32-S2, incluant le bootloader, la table de partitions et les pilotes périphériques, éliminant le besoin d'implémenter l'initialisation bas niveau du SoC à partir de zéro.
**Comment ça marche :** ESP-IDF est un système de construction basé sur CMake (scripts Python pour la gestion de la chaîne d'outils et la configuration) qui regroupe les chaînes d'outils de compilation Xtensa/RISC-V, le noyau FreeRTOS, les abstractions HAL et les projets d'exemple. Il s'exécute sur Windows, Linux et macOS, ciblant ESP8266/ESP8285 (via RTOS SDK), ESP32 (Xtensa dual-core), ESP32-S2/S3 (Xtensa single/dual-core avec Wi-Fi 4 + BLE) et les séries ESP32-C/H/P (RISC-V). Les composants principaux sont écrits en C/C++ ; la sortie de construction est des binaires ELF flashés via UART ou USB.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le concepteur fabless de la famille ESP32 et maintient ESP-IDF comme framework de développement officiel. Le framework supporte les SoCs propriétaires Xtensa et basés sur RISC-V d'Espressif, qui sont largement déployés dans les applications IoT et edge chinoises.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Stable (★ 900 sur Gitee, 397 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-idf
---
