---
## EspressifSystems/esp-insights [MODIFIÉ]
**Type :** Framework
**Domaine :** IoT
**Score de pertinence :** 78/100
**Problème résolu :** Activer la surveillance à distance et les diagnostics des appareils ESP32 sur le terrain en capturant et téléchargeant les journaux d'erreurs, avertissements, raisons de réinitialisation, coredumps, métriques et événements personnalisés vers un tableau de bord cloud, sans nécessiter d'accès physique ou de débogage sur site.
**Comment ça marche :** ESP Insights est un agent firmware qui s'intègre à ESP-IDF v5.1+ et s'exécute sur les microcontrôleurs de la famille ESP32 (cœurs Xtensa et RISC-V). Il se branche dans les macros de journalisation ESP (ESP_LOGE, ESP_LOGW) et les APIs d'événements personnalisés (ESP_DIAG_EVENT) pour capturer les données de diagnostics, puis les télécharge via HTTPS vers le cloud ESP Insights ou le cloud ESP RainMaker. L'agent suit l'utilisation du heap, la force du signal Wi-Fi, les raisons de réinitialisation et les traces de registres/pile des coredumps. La configuration se fait via menuconfig ; le langage principal est C avec intégration au système de compilation ESP-IDF.
**Spécificité chinoise :** Espressif Systems (Shanghai) a conçu la famille ESP32 (cœurs Xtensa et RISC-V avec variantes Wi-Fi 4 et Bluetooth). ESP Insights est le framework de diagnostics pour ces puces et s'intègre à la plateforme cloud IoT ESP RainMaker propre à Espressif.
**Équivalent occidental :** AWS IoT Device Defender (Amazon), Azure IoT Hub diagnostics (Microsoft)
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-insights
---
