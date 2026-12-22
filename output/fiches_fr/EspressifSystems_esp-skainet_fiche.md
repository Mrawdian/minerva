---
## EspressifSystems/esp-skainet
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Activer la détection de mot de réveil et la reconnaissance de commandes vocales hors ligne sur les microcontrôleurs ESP32/ESP32-S3 à ressources limitées sans connectivité cloud. Fournit WakeNet (moteur de mot de réveil à faible consommation mémoire) et MultiNet (reconnaissance de commandes prenant en charge jusqu'à 200 commandes en chinois/anglais sans réentraînement du modèle).
**Comment ça marche :** ESP-Skainet est un SDK Espressif construit sur ESP-IDF (le framework ESP32/ESP32-S3) qui intègre des modèles de réseaux de neurones pré-entraînés pour les tâches de parole : WakeNet pour la détection de mot de réveil et MultiNet pour la classification de commandes. Il inclut un module Audio Front-End (AFE) qui enchaîne l'annulation d'écho acoustique (AEC), la détection d'activité vocale (VAD), la séparation de source aveugle (BSS) et la suppression du bruit (NS). Le code est basé sur le C, s'exécute sur les cœurs Xtensa (ESP32) et les cœurs RISC-V (ESP32-S3), et accepte les entrées audio des microphones ou des fichiers PCM/WAV. ESP32-S3 est recommandé car il dispose d'instructions IA et de PSRAM SPI octal pour les modèles plus volumineux.
**Spécificité chinoise :** Espressif Systems (Shanghai) a conçu les SoC ESP32 et ESP32-S3. Le moteur WakeNet d'ESP-Skainet inclut des mots de réveil pré-entraînés pour Alexa, Tmall Genie (天猫精灵) et XiaoAI Assistant (小爱同学), reflétant la localisation aux cas d'usage d'interface vocale en chinois.
**Équivalent occidental :** Amazon Alexa Voice Service SDK (Amazon), Google Speech-to-Text modèles on-device (Google), moteur de mot de réveil Porcupine (Picovoice)
**Maturité :** Actif (★ 25 sur Gitee, 11 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-skainet
---
