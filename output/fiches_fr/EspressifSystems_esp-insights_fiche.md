---
## EspressifSystems/esp-insights
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 78/100
**Problème résolu :** Activer les diagnostics à distance et l'observabilité des appareils ESP déployés sur le terrain en capturant et téléchargeant les journaux d'erreurs, avertissements, métriques, coredumps et raisons de réinitialisation vers un tableau de bord cloud, permettant aux développeurs d'identifier les problèmes spécifiques au terrain qui ne peuvent pas être reproduits en laboratoire.
**Comment ça marche :** ESP Insights est un agent firmware (C/C++) intégré dans ESP-IDF v5.1+ qui se connecte au système de journalisation (macros ESP_LOGE, ESP_LOGW), capture les événements de diagnostic (via ESP_DIAG_EVENT), les résumés de coredump, les raisons de réinitialisation et les métriques d'exécution (heap, Wi-Fi RSSI). Il transmet cette télémétrie via HTTPS vers soit le cloud ESP Insights, soit le cloud ESP RainMaker. L'agent s'exécute sur les appareils de la famille ESP32 (cœurs Xtensa et cœurs RISC-V de la série ESP32-C/H/P) et est configuré via menuconfig.
**Spécificité chinoise :** ESP Insights est maintenu par Espressif Systems (Shanghai), le concepteur fabless de la famille de SoC Wi-Fi/Bluetooth ESP32. Le framework est conçu pour l'écosystème ESP32 d'Espressif et s'intègre avec ESP RainMaker (plateforme cloud IoT d'Espressif) pour l'agrégation de télémétrie des appareils.
**Équivalent occidental :** AWS IoT Device Defender (Amazon), Azure Insights (Microsoft), Memfault (indépendant), Golioth cloud SDK (indépendant)
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-insights
---
