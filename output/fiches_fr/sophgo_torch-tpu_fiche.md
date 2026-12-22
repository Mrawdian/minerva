---
## sophgo/torch-tpu
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 36/100
**Problème résolu :** Exécuter des modèles PyTorch sur des dispositifs TPU Sophgo (SG2260, TPU1686) avec support pour l'entraînement distribué via le parallélisme tensoriel Megatron et DeepSpeed. Fournit des modes d'exécution JIT et eager pour connecter les flux de travail PyTorch aux accélérateurs Sophgo.
**Comment ça marche :** Torch-TPU est une extension PyTorch (C++ + Python) qui s'interface avec les bibliothèques runtime TPU Sophgo (tpuv7-runtime, firmware TPU1686). Elle supporte le déploiement de modèles en modes JIT et eager, s'intègre avec DeepSpeed Zero Stage 1/2 pour l'entraînement distribué avec déchargement CPU, et le parallélisme tensoriel Megatron pour les modèles de grande taille. Le système de construction utilise CMake et nécessite Docker pour l'isolation de l'environnement ; le développement implique de reconstruire les extensions C++ et le firmware lorsque le code du kernel change.
**Spécificité chinoise :** Sophgo (fabless chip company basée à Pékin) conçoit les dispositifs TPU (accélérateurs d'inférence SG2260, TPU1686) pour lesquels cette extension est construite. Le dépôt cible l'architecture TPU propriétaire Sophgo et repose sur les bibliothèques runtime et le firmware fournis par Sophgo.
**Équivalent occidental :** Aucun — aucun équivalent non-chinois identifié
**Maturité :** Expérimental (★ 14, mis à jour 2026-01)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/torch-tpu
---
