---
## EspressifSystems/esp-skainet
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Fournir la détection de mot d'activation et la reconnaissance de commandes vocales sur appareil pour ESP32/ESP32-S3 sans nécessiter de connectivité cloud. Activer des assistants vocaux toujours à l'écoute avec une empreinte mémoire faible sur les microcontrôleurs d'Espressif.
**Comment ça marche :** ESP-Skainet regroupe deux modèles d'inférence : WakeNet (détecteur de mot d'activation) et MultiNet (reconnaisseur de commandes vocales supportant jusqu'à 200 commandes en chinois/anglais). Les deux s'exécutent hors ligne via ESP-IDF sur ESP32 (Xtensa LX6 bi-cœur, 2–8 MB RAM) ou ESP32-S3 (Xtensa LX7 bi-cœur avec accélération IA, PSRAM SPI octuple). L'entrée audio provient d'un microphone, d'une carte SD ou d'un WAV/PCM stocké en flash. Le module Audio Front-End (AFE) fournit AEC, VAD, BSS et suppression du bruit ; l'AFE à deux microphones est qualifié Alexa. Les modèles sont pré-entraînés ; aucun réentraînement requis pour de nouvelles commandes.
**Spécificité chinoise :** Espressif (Shanghai) a conçu les microcontrôleurs Xtensa ESP32 et ESP32-S3 et le SDK esp-idf. ESP-Skainet inclut des modèles de mots d'activation pour les commandes en chinois (Tmall Genie / 天猫精灵, Xiao Ai Tong Xue / 小爱同学) et supporte un vocabulaire de commandes vocales en chinois tel que « Allumer le climatiseur » (打开空调) et « Allumer la lumière de la chambre » (打开卧室灯).
**Équivalent occidental :** Intégration Alexa Voice Service pour AWS IoT Core (Amazon), SDK Google Home (Google)
**Maturité :** Actif (★ 25 sur Gitee, 11 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-skainet
---
