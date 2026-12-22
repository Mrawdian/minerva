---
## sophgo/libsophon
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 71/100
**Problème résolu :** Fournit les pilotes du noyau Linux et les bibliothèques d'exécution (bmlib, TPU runtime, bmcv) pour les SoCs d'inférence IA BM168x et SG200x de Sophgo, permettant au code applicatif d'invoquer les accélérateurs TPU, VPU, JPU et VPP.
**Comment ça marche :** libsophon comprend les pilotes du noyau Linux (pour les modules TPU/VPU/JPU/VPP), la couche d'abstraction d'exécution bmlib, l'exécution d'inférence TPU avec support de quantification statique (int8), la bibliothèque de traitement d'image bmcv, et les outils d'administration (bm-smi). Écrit en C/C++ ; compilé avec CMake/Ninja ; supporte l'hôte x86_64 PCIe, ARM64 et Loongarch64 via les chaînes d'outils de compilation croisée ; firmware chargé via /lib/firmware. Les programmes de test incluent bmrt_test pour l'inférence et bm-smi pour la surveillance des appareils.
**Spécificité chinoise :** Sophgo (算能科技) est une fabless company basée à Pékin qui conçoit les SoCs d'inférence TPU BM1684/BM1684X/BM1688 (avec cœurs ARM Cortex-A) et les SoCs de vision CV180x/CV181x/SG200x (construits sur les cœurs RISC-V T-Head C906, avec SG2000/SG2002 portant également Cortex-A53) que ce runtime cible ; prend également en charge les CPU serveur RISC-V SG2042/SG2044.
**Équivalent occidental :** NVIDIA CUDA Toolkit, Intel OpenVINO, Qualcomm Hexagon SDK
**Maturité :** Actif (★ 28, 17 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/libsophon
---
