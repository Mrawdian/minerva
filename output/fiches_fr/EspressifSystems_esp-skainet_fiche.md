---
## EspressifSystems/esp-skainet
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Activer la détection de mot de réveil hors ligne et la reconnaissance de commandes vocales sur les microcontrôleurs ESP32/ESP32-S3 à ressources limitées sans dépendance au cloud. Fournir les modèles WakeNet et MultiNet pré-entraînés optimisés pour une consommation faible en mémoire et en énergie, avec support des mots de réveil personnalisés et jusqu'à 200 commandes.
**Comment ça marche :** ESP-Skainet est un framework basé sur ESP-IDF fournissant deux principaux moteurs d'inférence : WakeNet (détection de mot de réveil) et MultiNet (reconnaissance de commandes vocales sans réentraînement du modèle). Le composant Audio Front-End intègre l'annulation d'écho acoustique (AEC), la détection d'activité vocale (VAD), la séparation aveugle de sources (BSS) et la suppression de bruit (NS) en utilisant un réseau de deux microphones. Le code est en C/C++ construit sur ESP-IDF ; l'entrée audio provient de microphones, de fichiers WAV/PCM en mémoire flash ou de carte SD ; cible ESP32 (Xtensa LX6 bi-cœur, Bluetooth 4.2 + Wi-Fi 4) et ESP32-S3 (Xtensa LX7 bi-cœur, Bluetooth 5 LE + Wi-Fi 4), avec ESP32-S3 recommandé pour les commandes vocales en raison du support des instructions IA et du PSRAM SPI octal haute vitesse.
**Spécificité chinoise :** Espressif (Shanghai, fabless) a conçu les puces ESP32 et ESP32-S3 utilisées comme plateformes cibles uniques. Les mots de réveil incluent les noms d'assistants vocaux chinois ('天猫精灵' / Tmall Genie, '小爱同学' / Xiao Ai Tong Xue) et les exemples de commandes sont en chinois simplifié ('打开空调', '打开卧室灯').
**Équivalent occidental :** Pico Voice Leopard, Edge Impulse ML inference for microcontrollers (Edge Impulse), TensorFlow Lite for Microcontrollers (Google)
**Maturité :** Actif (★ 25 sur Gitee, 11 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-skainet
---
