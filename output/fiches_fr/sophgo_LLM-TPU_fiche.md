---
## sophgo/LLM-TPU
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Déployer des modèles d'IA générative courants (LLMs, modèles vision-langage, embeddings, TTS, reranking) sur les SoCs TPU d'inférence Sophgo BM1684X/BM1688 via une compilation de modèle automatisée à partir des poids HuggingFace vers le format bmodel, avec support de la quantification et de l'inférence multi-puce.
**Comment ça marche :** LLM-TPU fournit un pipeline de compilation basé sur Python (`llm_convert.py`) qui convertit les poids de modèles HuggingFace directement au format bmodel Sophgo pour l'exécution TPU. Le framework supporte une large gamme de modèles génératifs (Qwen, Llama, DeepSeek, InternVL, MiniCPM, etc.) avec des implémentations de référence en Python et C++. Les modèles sont optimisés via la quantification AWQ/GPTQ, la compilation dynamique, la gestion du KV-cache et le parallélisme multi-puce. BM1684X et BM1688 sont des SoCs TPU basés sur ARM Cortex-A avec accélération tenseur dédiée pour les charges de travail d'inférence.
**Spécificité chinoise :** Sophgo (算能科技) est une fabless AI-chip company chinoise dont les lignes de TPU BM1684X/BM1688 sont les accélérateurs d'inférence cibles ; le dépôt est officiellement maintenu par Sophgo comme framework de déploiement principal pour leurs cœurs de processeur tenseur.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), runtimes MobileNet, Qualcomm SNPE
**Maturité :** Actif (★ 325, 61 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/LLM-TPU
---
