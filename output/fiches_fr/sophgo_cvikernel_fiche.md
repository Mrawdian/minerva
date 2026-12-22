---
## sophgo/cvikernel
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 57/100
**Problème résolu :** Générer des instructions TPU pour les accélérateurs d'inférence de la série BM de Sophgo, fonctionnant comme une couche d'assemblage pour programmer l'unité de traitement tensoriel sans construction manuelle de bytecode.
**Comment ça marche :** bmkernel est une bibliothèque C/C++ qui traduit les opérations TPU de haut niveau en séquences d'instructions pour les SoCs de la série BM de Sophgo (par exemple BM1880v2). Elle produit à la fois des bibliothèques dynamiques (libbmkernel.so) et des archives statiques (libbmkernel-static.a), plus un utilitaire readcmdbuf pour l'inspection du buffer de commandes. La compilation est basée sur CMake avec configuration par puce ; aucune dépendance externe n'est requise. La bibliothèque cible les SoCs d'inférence de Sophgo qui intègrent des cœurs de processeur ARM Cortex-A avec l'accélérateur TPU propriétaire.
**Spécificité chinoise :** Sophgo (算能科技), une fabless basée à Pékin, conçoit les SoCs TPU d'inférence de la série BM que cette bibliothèque cible. Le dépôt fournit la génération d'instructions de bas niveau spécifiquement pour l'architecture accélératrice tensorielle de Sophgo.
**Équivalent occidental :** Aucun — la plupart des SDK TPU occidentaux et de cœurs tensoriel (NVIDIA CUDA, Intel Xe, Qualcomm Hexagon) sont des générateurs d'instructions propriétaires fermés ou spécifiques aux fournisseurs pour leur propre matériel ; les bibliothèques d'instructions TPU open-source au niveau assemblage direct pour les accélérateurs d'inférence tiers sont peu courants sur le marché occidental.
**Maturité :** Actif (★ 2, 7 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cvikernel
---
