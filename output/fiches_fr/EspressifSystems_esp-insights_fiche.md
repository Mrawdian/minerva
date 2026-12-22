---
## EspressifSystems/esp-insights
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 78/100
**Problème résolu :** Collecter et transmettre les diagnostiques d'exécution (journaux d'erreurs/avertissements, traces de pile, métriques, vidages mémoire) depuis des dispositifs ESP32/ESP8266 déployés sur le terrain vers un tableau de bord cloud, permettant le débogage post-déploiement des défaillances spécifiques à l'environnement (interruptions Wi-Fi, plantages selon les modèles d'utilisation particuliers) sans accès physique.
**Comment ça marche :** Un composant micrologiciel agent (C, intégré à ESP-IDF v5.1+) capture les journaux console ESP_LOGE/ESP_LOGW, les résumés de vidage mémoire, les raisons de réinitialisation et les événements personnalisés via l'API ESP_DIAG_EVENT; transmet via HTTPS (par défaut) ou un transport configurable vers Insights Espressif ou le cloud RainMaker. Le tableau de bord web visualise les journaux d'erreurs, les métriques (heap, force du signal), les variables et l'analytique de groupe de dispositifs. Nécessite l'activation de menuconfig et une clé d'authentification.
**Spécificité chinoise :** Maintenu par Espressif Systems (乐鑫, Shanghai), le fournisseur principal de SoC ESP32/ESP8266; le miroir Gitee est synchronisé avec le dépôt GitHub en amont. Cible nativement les puces Espressif; aucune intégration cloud spécifique à la Chine au-delà du support facultatif du cloud RainMaker.
**Équivalent occidental :** AWS IoT Device Defender (AWS), Azure IoT Device Telemetry (Microsoft), diagnostiques Google Cloud IoT Core Stackdriver. Aucun équivalent entièrement open-source offrant un vidage mémoire intégré + télémétrie multi-canal pour microcontrôleurs.
**Maturité :** Actif (★ 2, mis à jour 2026-12)
**Langue :** Anglais
**Gitee :** https://gitee.com/EspressifSystems/esp-insights
---
