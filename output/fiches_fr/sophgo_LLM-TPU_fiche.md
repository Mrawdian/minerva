---
## sophgo/LLM-TPU [MODIFIÉ]
**Type :** Tool
**Domaine :** Embarqué
**Score de pertinence :** 75/100
**Problème résolu :** Déployer des modèles d'IA générative quantifiés (LLM, VLM, synthèse vocale, embedding) sur les accélérateurs TPU SOPHGO BM1684X/BM1688 sans chaînes d'outils propriétaires, en utilisant les poids HuggingFace en entrée.
**Comment ça marche :** Le projet fournit llm_convert.py pour la compilation directe HuggingFace-vers-bmodel, les noyaux d'inférence optimisés ciblant les TPU BM1684X/BM1688/CV186X avec support de la quantification AWQ/GPTQ, KV-cache et parallélisme multi-puce. Les implémentations de référence en Python et C++ couvrent la génération de texte (Qwen, Llama, DeepSeek), les modèles vision-langage (InternVL, MiniCPM, Qwen-VL), les tâches audio (Qwen3-TTS) et l'embedding (Qwen3-Embedding). Les bmodels précompilés disponibles en téléchargement éliminent les dépendances de compilation.
**Spécificité chinoise :** SOPHGO est une entreprise de semi-conducteurs basée à Pékin spécialisée dans les TPU accélérateurs IA ; BM1684X et BM1688 sont des designs TPU chinois autochtones en concurrence avec NVIDIA et d'autres accélérateurs occidentaux dans l'espace de l'IA embarquée.
**Équivalent occidental :** NVIDIA TensorRT (CUDA propriétaire uniquement), Qualcomm AI Engine Stack (spécifique à Snapdragon), MediaTek NeuroPilot (IA embarquée basée sur ARM), Hugging Face Optimum avec backends spécifiques au matériel (agnostique fournisseur mais couverture TPU limitée)
**Maturité :** Actif (★ 325, 61 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/LLM-TPU
---
