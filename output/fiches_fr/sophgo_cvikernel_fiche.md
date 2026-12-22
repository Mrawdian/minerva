---
## sophgo/cvikernel
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 57/100
**Problème résolu :** Générer des séquences d'instructions TPU optimisées pour les accélérateurs d'inférence de la série BM de Sophgo, en éliminant l'assemblage manuel et en fournissant une interface programmatique pour coder les opérations tensorielles.
**Comment ça marche :** bmkernel est une bibliothèque C++ qui accepte des descriptions d'opérations tensorielles de haut niveau et génère des codes d'instructions TPU de bas niveau pour le BM1880v2 de Sophgo et d'autres SoCs de la série BM. Elle produit des bibliothèques partagées (.so) et statiques (.a), ainsi qu'un outil de ligne de commande (readcmdbuf) pour l'inspection d'instructions. La bibliothèque n'a pas de dépendances externes et est construite avec CMake ; les cibles de compilation sont spécifiées au moment de la construction (par exemple, -DCHIP=BM1880v2).
**Spécificité chinoise :** Sophgo (算能科技), une fabless basée à Pékin, conçoit les SoCs TPU d'inférence de la série BM (BM1880v2, BM1684, BM1684X, BM1688) que vise cette bibliothèque. cvikernel sert de couche de génération d'instructions pour le déploiement de modèles d'apprentissage profond sur les accélérateurs tensoriels propriétaires de Sophgo.
**Équivalent occidental :** Backend compilateur TVM (Apache Software Foundation), MLIR avec dialectes TPU personnalisés (Projet LLVM), NVIDIA CUTLASS (NVIDIA) — bien qu'aucun ne fournisse une parité de fonctionnalités exacte pour un ISA TPU fabless tiers
**Maturité :** Actif (★ 2, 7 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cvikernel
---
