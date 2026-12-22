---
## EspressifSystems/esp-insights
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 78/100
**Problème résolu :** Activer les diagnostics distants et l'observabilité pour les appareils ESP32 en production. Capturer et télécharger les données d'exécution du micrologiciel (journaux, plantages, métriques, événements personnalisés) sur un tableau de bord en nuage pour le débogage de terrain sans accès physique.
**Comment ça marche :** ESP Insights se compose d'un agent micrologiciel qui s'intègre aux applications ESP-IDF v5.1+ via menuconfig. L'agent se branche sur la structure de journalisation ESP (ESP_LOGE, ESP_LOGW) et capture les événements de diagnostic (événements personnalisés via ESP_DIAG_EVENT), les vidages de mémoire, les raisons des réinitialisations et les métriques (heap, RSSI Wi-Fi). Les données sont transportées via HTTPS vers le nuage ESP Insights ou le nuage ESP RainMaker. La base de code est en C/C++ et s'exécute sur les variantes Espressif Xtensa (ESP32, ESP32-S3) et RISC-V (ESP32-C3, ESP32-C6).
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) a conçu les puces ESP32 et ESP32-S3 (Wi-Fi 4 + Bluetooth) et le kit de développement logiciel open-source ESP-IDF sur lequel cet agent de diagnostic est construit. ESP Insights s'intègre à la plateforme en nuage ESP RainMaker propre à Espressif pour la connectivité en nuage des appareils.
**Équivalent occidental :** AWS IoT Device Defender (Amazon), Azure IoT Hub monitoring (Microsoft), Google Cloud IoT monitoring
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-insights
---
