---
## EspressifSystems/ESP8266_RTOS_SDK
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 87/100
**Problème résolu :** Fournit un SDK et une chaîne d'outils basés sur RTOS pour développer le firmware de l'ESP8266 (SoC Wi-Fi Xtensa L106 single-core). Le dépôt est désormais en mode maintenance ; les versions v3.x adoptent une structure de style esp-idf pour maintenir un alignement plus étroit avec la famille SDK ESP32.
**Comment ça marche :** Le SDK est construit sur FreeRTOS, lwIP et mbedTLS ; il inclut les pilotes Wi-Fi, la pile TCP/IP et les pilotes périphériques pour l'ESP8266. Le développement utilise la chaîne d'outils GCC xtensa-lx106-elf (v8.4.0 pour SDK v3.x, v4.8.5 pour les versions antérieures). Le projet est organisé en branches master (intégration) et release ; v3.x cible le framework de style esp-idf tandis que les versions antérieures utilisent l'architecture héritée. Le système de build utilise Make.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) a conçu la puce ESP8266. Le SDK est le moyen officiel et principal de développer des applications pour ce module Wi-Fi chinois largement déployé utilisé dans les appareils IoT grand public et les dispositifs périphériques industriels à travers l'Asie.
**Équivalent occidental :** nRF5 SDK, Pico SDK (Raspberry Pi), STM32Cube (STMicroelectronics)
**Maturité :** Actif (★ 101 sur Gitee, 67 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
