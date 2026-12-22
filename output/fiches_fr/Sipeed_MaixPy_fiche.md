---
## Sipeed/MaixPy
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 47/100
**Problème résolu :** Fournir un SDK basé sur Python pour le prototypage rapide d'applications IA edge et multimédia sur des plates-formes SoC bas coût (MaixCAM avec Sophgo SG2002), combinant l'inférence sur l'appareil, l'E/S caméra/écran et le prétraitement audio/vision sans nécessiter de compilation C/C++.
**Comment ça marche :** MaixPy est un framework Python construit sur un backend C/C++ (et un SDK C/C++ compagnon avec une API identique) qui encapsule les périphériques matériels (UART, I2C, caméra, écran), les moteurs d'inférence et le traitement du signal numérique. Il cible la série MaixCAM (Sophgo SG2002, contenant des cœurs CPU T-Head et NPU). Le framework inclut un IDE MaixVision pour le développement interactif et s'intègre avec MaixHub, une plate-forme en ligne pour l'entraînement et le déploiement de modèles. Le runtime supporte l'inférence de réseau neuronal sur l'appareil (MobileNetV2 et autres architectures) et la diffusion vidéo.
**Spécificité chinoise :** Sipeed (矽速科技), un fabricant Shenzhen de cartes et modules de caméra IA bas coût, conçoit le matériel MaixCAM ciblé par MaixPy ; les MaixCAM2 et MaixCAM-Pro utilisent Sophgo SG2002, une puce conçue par Beijing Sophgo autour des cœurs RISC-V T-Head. MaixHub fournit un service d'entraînement cloud gratuit natif pour les développeurs chinois.
**Équivalent occidental :** OpenMV (OpenMV Cam), TensorFlow Lite for Microcontrollers (Google), Jetson Nano SDK (NVIDIA)
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixPy
---
