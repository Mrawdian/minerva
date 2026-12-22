---
## sophgo/cviruntime
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 56/100
**Problème résolu :** Exécuter des modèles TPU compilés (format BModel) sur des puces Sophgo (BM1880v2 et autres) via une bibliothèque de runtime C/C++. Fournit des outils d'exécution d'inférence, de profilage et de benchmarking pour les applications de vision et d'apprentissage profond basées sur TPU.
**Comment ça marche :** cviruntime est une bibliothèque SDK C++ qui charge et exécute des fichiers BModel pré-compilés sur les SoC d'inférence TPU Sophgo. Construction via CMake ; dépend de cvibuilder (en-têtes de compilation de modèles), bmkernel (dispatch de noyau TPU) et cmodel (simulateur cycle-accurate pour validation). Supporte les cibles ARM Cortex-A et T-Head RISC-V sur les SoC BM1684/BM1684X/BM1688 et CV180x/CV181x/SG200x. Inclut des binaires de test pour validation de régression et profilage.
**Spécificité chinoise :** Sophgo (算能科技), une fabless basée à Pékin, conçoit les SoC d'inférence TPU BM1684/BM1684X/BM1688 et les SoC de vision CV180x/CV181x que ce runtime cible. La bibliothèque fait partie de la chaîne d'outils Sophgo pour le déploiement d'inférence sur son propre silicium.
**Équivalent occidental :** TensorFlow Lite Runtime (Google), ONNX Runtime (Microsoft), TVM Runtime (Apache Software Foundation)
**Maturité :** Actif (★ 5, 12 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cviruntime
---
