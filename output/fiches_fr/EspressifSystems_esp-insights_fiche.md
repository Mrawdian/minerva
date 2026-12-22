---
## EspressifSystems/esp-insights
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 78/100
**Problème résolu :** Activer les diagnostics à distance et l'observabilité pour les dispositifs ESP32 déployés sur le terrain en capturant les journaux d'erreurs/d'avertissements, les vidages de mémoire, les métriques et les événements personnalisés, puis en les téléchargeant vers un tableau de bord cloud pour la surveillance de la santé sans accès physique.
**Comment ça marche :** ESP Insights est un agent firmware (C/C++) intégré dans ESP-IDF v5.1+ qui s'accroche au système de journalisation (macros ESP_LOGE/ESP_LOGW) et à l'API d'événements de diagnostic (ESP_DIAG_EVENT) pour collecter les données d'exécution. Il capture les résumés de vidage mémoire, les métriques de mémoire, la puissance du signal Wi-Fi et les variables d'état du dispositif, puis les regroupe et les télécharge via HTTPS soit vers le cloud ESP Insights soit vers le cloud ESP RainMaker. La configuration est gérée via menuconfig et compilée dans le firmware de l'application pour les cibles ESP8266, ESP32, ESP32-S2/S3/C3/C6/H2 et ESP32-P4.
**Spécificité chinoise :** Espressif Systems (Shanghai, fabless) a conçu toutes les variantes de puces ESP32 que cet agent de diagnostic cible ; le framework s'intègre au cloud ESP Insights propre d'Espressif et au backend cloud ESP RainMaker pour les déploiements IoT chinois et mondiaux.
**Équivalent occidental :** AWS IoT Device Defender (Amazon Web Services), Azure IoT Hub monitoring (Microsoft), Google Cloud IoT monitoring (retiré 2023)
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-insights
---
