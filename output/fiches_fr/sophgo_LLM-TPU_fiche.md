---
## sophgo/LLM-TPU
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Déployer des modèles d'IA générative quantifiés (LLM, VLM, synthèse vocale, embedding) sur les accélérateurs d'inférence TPU BM1684X/BM1688 de Sophgo sans optimisation manuelle couche par couche ; le projet fournit des convertisseurs de modèles (HuggingFace → bmodel), des stacks d'exécution et des implémentations de référence pour l'inférence.
**Comment ça marche :** LLM-TPU est un framework d'inférence qui accepte les poids de modèles HuggingFace via un script convertisseur Python (llm_convert.py), les compile au format propriétaire bmodel de Sophgo et s'exécute sur les SoC TPU BM1684X/BM1688 (cœurs ARM Cortex-A). La stack inclut des applications de démonstration Python et C++ pour la génération de texte, les tâches vision-langage (entrée image/vidéo), le traitement audio (TTS, embeddings) et le parallélisme multi-puce. Les modèles supportent la quantification AWQ/GPTQ et l'optimisation du cache KV pour une latence plus faible.
**Spécificité chinoise :** Sophgo (算能科技), une fabless basée à Pékin, maintient ce projet comme stack d'inférence officielle pour ses accélérateurs TPU BM1684X/BM1688 ; les séries BM sont conçues spécifiquement pour l'IA générative en périphérie sur serveurs x86 et ARM, ainsi que sur les appareils embarqués des déploiements IoT chinois.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), vLLM (UC Berkeley)
**Maturité :** Actif (★ 325, 61 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/LLM-TPU
---
