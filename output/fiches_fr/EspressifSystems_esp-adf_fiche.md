---
## EspressifSystems/esp-adf
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 74/100
**Problème résolu :** Fournir un framework d'application haut niveau pour le développement de produits audio, vidéo et IoT sur ESP32 et ESP32-S2, en abstraisant la complexité des pilotes ESP-IDF bas niveau. ADF v3.0 redéfinit l'architecture autour de services modulaires et d'un pipeline multimédia (ESP-GMF) pour réduire la consommation de ressources et améliorer la réutilisation du code.
**Comment ça marche :** ESP-ADF est un framework en couches construit au-dessus d'ESP-IDF (v5.5.2+). ADF v3.0 intègre ESP-GMF (General Multimedia Framework) en tant que pipeline multimédia central, décomposant la lecture audio/vidéo, la surveillance de batterie et OTA en modules de service autonomes appelables par MCP. Le framework supporte le développement en C/C++, MicroPython et Arduino. Les cibles matérielles sont les SoCs ESP32 et ESP32-S2 (noyaux Xtensa) ; la base de code est principalement en C avec des liaisons Python optionnelles.
**Spécificité chinoise :** Espressif Systems (Shanghai) a conçu les SoCs ESP32 et ESP32-S2 ; ADF est le framework propriétaire d'Espressif pour ces puces. Le framework cible la connectivité Wi-Fi 4 et Bluetooth 5 sur ESP32 et ESP32-S2.
**Équivalent occidental :** nRF Connect SDK (Nordic Semiconductor), STM32Cube (STMicroelectronics), Azure RTOS (Microsoft)
**Maturité :** Actif (★ 75 sur Gitee, 9 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-adf
---
