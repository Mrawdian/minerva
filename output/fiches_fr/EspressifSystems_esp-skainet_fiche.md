---
## EspressifSystems/esp-skainet
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Activer la détection de mot-clé et la reconnaissance de commandes vocales sur des microcontrôleurs ESP32/ESP32-S3 à ressources limitées sans connectivité cloud. Fournit l'inférence hors ligne pour détecter les mots-clés personnalisés (par exemple « Alexa », « Hi ESP ») et plus de 200 commandes vocales en chinois/anglais avec prétraitement audio intégré (AEC, VAD, suppression du bruit).
**Comment ça marche :** ESP-Skainet est un framework C/C++ construit sur l'RTOS ESP-IDF pour la série ESP32. Les composants principaux incluent WakeNet (moteur de détection de mot-clé), MultiNet (modèle de reconnaissance de commande) et le module Audio Front-End (AFE) implémentant AEC, VAD, BSS et NS via DSP en virgule fixe. Les modèles sont déployés en tant que poids TensorFlow Lite quantifiés ou binaires propriétaires. L'entrée audio provient de microphones PDM/I2S intégrés ou du stockage de fichiers (flash/carte SD) ; la sortie via liaison série/UART ou rappels locaux. Nécessite la chaîne d'outils ESP-IDF et optionnellement la documentation ESP-SR pour la personnalisation des modèles.
**Spécificité chinoise :** Espressif Systems (Shanghai) est le fournisseur de SoC fabless derrière ESP32/ESP32-S3 ; ce framework fait partie de la pile de reconnaissance vocale officielle d'Espressif. Le projet cible les assistants vocaux chinois (« 天猫精灵 », « Xiaomi ») et les vocabulaires de commandes chinoises comme cas d'usage principaux. AFE qualifié pour la certification Amazon Alexa Built-in, indiquant la conformité aux normes internationales de front-end audio plutôt qu'aux normes spécifiques au chinois.
**Équivalent occidental :** Amazon Alexa Voice Service (AVS) Device SDK (C++, cloud-first), Edge Impulse ML (quantification et déploiement embarqué), Mozilla DeepSpeech (désormais abandonné), Mycroft OpenVoiceOS (assistant vocal open-source, cloud optionnel)
**Maturité :** Actif (★ 25, 11 forks, mis à jour 2026-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/EspressifSystems/esp-skainet
---
