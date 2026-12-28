---
## sophgo/LLM-TPU [MODIFIÉ]
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Déployer les modèles d'IA générative courants (LLM, VLM, embeddings, TTS) sur les SoCs d'inférence TPU Sophgo BM1684X/BM1688 sans écrire de code TPU bas niveau. Fournit une compilation de modèle en un clic à partir des poids HuggingFace au format bmodel et des implémentations d'inférence de référence.
**Comment ça marche :** LLM-TPU est un compilateur et un cadre d'exécution qui convertit les modèles open-source populaires (Qwen, Llama, DeepSeek, InternVL, MiniCPM, etc.) en représentation intermédiaire propriétaire bmodel de Sophgo via llm_convert.py, puis les exécute sur BM1684X/BM1688 (cœurs ARM Cortex-A avec blocs TPU intégrés). Le projet fournit des implémentations de référence en Python et C++ pour chaque modèle, prenant en charge la quantification (AWQ/GPTQ), l'optimisation du cache KV et le parallélisme multi-puce. L'inférence s'exécute sur le CPU hôte ARM ou déporte le calcul vers le bloc TPU.
**Spécificité chinoise :** Sophgo (算能科技), une entreprise de semi-conducteurs fabless basée à Pékin, conçoit les SoCs d'inférence TPU BM1684X/BM1688 que ce dépôt cible. Le projet est officiellement maintenu par Sophgo et permet le déploiement de modèles d'IA courants sur son architecture TPU propriétaire.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Apache TVM (Apache Software Foundation)
**Maturité :** Actif (★ 325, 61 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/LLM-TPU
---
