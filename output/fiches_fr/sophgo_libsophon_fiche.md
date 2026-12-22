---
## sophgo/libsophon
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 71/100
**Problème résolu :** Fournit les pilotes Linux et les bibliothèques d'exécution pour les SoC d'inférence IA Sophgo (BM1684/BM1684X/BM1688 TPU, processeurs vision CV180x/CV181x), permettant aux applications tierces de décharger le calcul sur le TPU et d'accéder aux accélérateurs de traitement vidéo/image.
**Comment ça marche :** libsophon comprend les pilotes du noyau Linux (modules TPU, VPU, JPU, VPP), les bibliothèques d'exécution (bmlib pour la gestion des ressources, runtime TPU pour l'exécution des modèles, bmcv pour la vision par ordinateur), et les en-têtes de développement. Le système de compilation utilise CMake avec Ninja ou Make ; prend en charge la compilation croisée vers les cibles ARM64, LoongArch64, et x86_64 PCIe. Les images de firmware (a53lite_pkg.bin) doivent être installées dans /lib/firmware. Les binaires de test incluent bm-smi (gestion des appareils) et bmrt_test (validation de l'inférence).
**Spécificité chinoise :** Sophgo (算能科技) est une fabless chipmaker chinoise qui développe les SoC d'inférence TPU BM168x et les processeurs vision CV18x/SG200x. libsophon est la pile de pilotes et de runtime propriétaire pour ces puces Sophgo utilisées dans les applications d'IA en bordure et de vision embarquée.
**Équivalent occidental :** NVIDIA CUDA (NVIDIA), Intel OpenVINO (Intel), Qualcomm Hexagon SDK (Qualcomm)
**Maturité :** Actif (★ 28, 17 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/libsophon
---
