---
## sophgo/cviruntime
**Type :** Library
**Domaine :** Embarqué
**Score de pertinence :** 56/100
**Problème résolu :** Fournir une bibliothèque d'exécution et un SDK pour développer des applications ciblant le TPU SOPHGO (spécifiquement BM1880v2), permettant l'inférence de modèles sans accès direct aux chaînes d'outils de compilation propriétaires. Inclut des outils de test, d'évaluation comparative et de profilage pour les charges de travail accélérées par TPU.
**Comment ça marche :** cviruntime est une bibliothèque C/C++ qui se lie aux fichiers BMODEL compilés (format de modèle SOPHGO) générés en amont par cvibuilder. Il supporte deux modes d'exécution : exécution directe TPU via bmkernel, ou simulation de référence via cmodel. Le runtime s'intègre aux systèmes de construction basés sur cmake et fournit des utilitaires de test (test_cvimodel, test_bmnet_bmodel) pour valider l'inférence sur le SoC BM1880v2. Les dépendances incluent cvibuilder (génération d'en-têtes), bmkernel (appels de noyau TPU) et optionnellement cmodel (implémentation de référence CPU).
**Spécificité chinoise :** SOPHGO est un fournisseur de semi-conducteurs basé à Pékin spécialisé dans les accélérateurs IA/ML et la conception de TPU. Ce projet est le runtime officiel du SoC BM1880v2 de SOPHGO, profondément intégré dans leur pipeline de déploiement d'inférence et représentatif des efforts chinois d'accélération IA en périphérie industrielle.
**Équivalent occidental :** TensorFlow Lite (Google), TVM Runtime (Apache), NVIDIA TensorRT (sous-ensemble inférence uniquement)
**Maturité :** Actif (★ 5, 12 forks, mis à jour 2026-11)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/cviruntime
---
