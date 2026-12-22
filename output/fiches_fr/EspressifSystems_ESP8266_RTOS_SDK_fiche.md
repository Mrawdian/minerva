---
## EspressifSystems/ESP8266_RTOS_SDK
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 87/100
**Problème résolu :** Fournit un SDK basé sur RTOS pour le MCU Wi-Fi Xtensa single-core ESP8266, permettant le développement de firmware avec le planificateur FreeRTOS, la pile Wi-Fi (lwIP) et les pilotes matériels. Le SDK est hérité ; Espressif migre les utilisateurs vers le framework esp-idf unifié avec une version intermédiaire v3.0 prévue pour adopter l'architecture esp-idf.
**Comment ça marche :** Écrit en C, basé sur le noyau FreeRTOS et la pile TCP/IP lwIP. Inclut les pilotes Wi-Fi 4, mbedTLS pour TLS, cJSON pour l'analyse JSON, SPIFFS pour le stockage de fichiers et des projets d'exemple. La compilation nécessite la chaîne d'outils GCC xtensa-lx106-elf (v8.4.0 pour v3.0+, v4.8.5 pour v2.x). Cible le processeur Xtensa L106 single-core ESP8266. Le dépôt maintient les branches master (intégration) et release ; v3.0 prévue pour refactoriser le framework vers les conventions esp-idf et mettre à jour les bibliothèques principales.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) a conçu l'ESP8266 et maintient ce SDK open-source officiel. Le projet est spécifique à la famille de MCU Wi-Fi basse consommation ESP8266 d'Espressif, largement utilisée dans les produits IoT et systèmes embarqués chinois sensibles aux coûts.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Pico SDK (Raspberry Pi)
**Maturité :** Actif (★ 101 sur Gitee, 67 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/ESP8266_RTOS_SDK
---
