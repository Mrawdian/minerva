---
## sophgo/cvikernel
**Type :** Library
**Domaine :** Edge AI
**Score de pertinence :** 57/100
**Problème résolu :** Générer des instructions TPU pour les accélérateurs d'inférence de la série BM de Sophgo, par analogie avec la génération de code au niveau assembleur pour un jeu d'instructions de processeur. Fournit une API C/C++ pour émettre programmatiquement du microcode TPU sans encodage manuel d'instructions.
**Comment ça marche :** bmkernel est une bibliothèque C++ qui accepte des descriptions TPU d'opérations haut niveau et génère des binaires d'instructions bas niveau pour l'exécution sur les TPU Sophgo de la série BM (BM1880v2 est la cible principale supportée). Elle se compile via CMake et produit à la fois des bibliothèques partagées et statiques (libbmkernel.so, libbmkernel-static.a), sans dépendances externes. La sortie inclut un utilitaire lecteur de tampon de commandes (readcmdbuf) et des fichiers d'en-tête exposant l'API du noyau ; le README indique le support de plusieurs variantes de puces, bien que l'exemple de compilation montre BM1880v2.
**Spécificité chinoise :** Sophgo (算能科技) est une société de puces fabless chinoise spécialisée dans les SoC d'inférence IA ; cette bibliothèque cible les accélérateurs d'inférence basés sur TPU BM1684/BM1684X/BM1688 de Sophgo, qui sont déployés dans les appareils IA périphériques et les centres de données chinois.
**Équivalent occidental :** Compilateur NVDLA (NVIDIA), TVM (Apache Software Foundation) — bien que ces derniers ciblent des architectures d'accélérateurs différentes ou des piles de compilation ML plus larges plutôt qu'un jeu d'instructions TPU d'un seul fournisseur.
**Maturité :** Actif (★ 2, 7 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cvikernel
---
