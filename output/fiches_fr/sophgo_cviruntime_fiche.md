---
## sophgo/cviruntime
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 56/100
**Problème résolu :** Fournir une bibliothèque d'exécution et des outils de test pour déployer des réseaux de neurones entraînés sur des SoCs basés sur TPU Sophgo (BM1880v2 et autres), en supportant le chargement de modèles, l'exécution des inférences et l'évaluation comparative des performances.
**Comment ça marche :** cviruntime est une bibliothèque SDK C/C++ qui fait l'interface avec les accélérateurs d'inférence TPU de Sophgo. Elle dépend de cvibuilder (compilateur de modèles), bmkernel (bibliothèque de noyau TPU) et optionnellement de cmodel (simulateur de modèle C pour la vérification). Le système de compilation utilise CMake et cible des puces spécifiques (par exemple, BM1880v2). Il inclut des outils de test tels que test_bmnet_bmodel pour les tests de régression et le profilage des fichiers .bmodel compilés sur des entrées d'image.
**Spécificité chinoise :** Sophgo (算能科技), une fabless de Beijing, conçoit les SoCs d'inférence TPU BM1684/BM1684X/BM1688 et les SoCs de vision CV180x/CV181x que cette exécution cible. La bibliothèque permet le déploiement des inférences sur l'architecture TPU propriétaire de Sophgo dans toute leur gamme de produits SoC.
**Équivalent occidental :** TensorFlow Lite Runtime (Google), ONNX Runtime (Microsoft), TVM Runtime (Apache Software Foundation), LibTorch/PyTorch Mobile
**Maturité :** Actif (★ 5, 12 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cviruntime
---
