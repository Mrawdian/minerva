---
## sophgo/LLM-TPU
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 75/100
**Problème résolu :** Déployer des modèles d'IA générative courants (LLM, VLM, synthèse vocale, embedding) sur les SoCs TPU d'inférence Sophgo BM1684X/BM1688 sans optimisation manuelle du noyau. La boîte à outils automatise la conversion de modèles à partir des poids HuggingFace au format bmodel et fournit du code d'inférence de référence.
**Comment ça marche :** LLM-TPU comprend un compilateur de modèles (llm_convert.py) qui convertit les modèles PyTorch/HuggingFace au format binaire bmodel de Sophgo, un runtime d'inférence TPU pour BM1684X/BM1688 (cœurs ARM Cortex-A), et des implémentations de référence bilingues (Python/C++) pour des dizaines de modèles. Il supporte la quantification (AWQ, GPTQ), la compilation de forme dynamique, l'optimisation du KV-Cache et le parallélisme multi-puce. Le projet inclut des binaires de modèles pré-compilés disponibles au téléchargement, réduisant les frais de compilation.
**Spécificité chinoise :** Sophgo est une fabless basée à Pékin qui conçoit les SoCs d'inférence TPU BM1684X et BM1688 (dotés de processeurs ARM Cortex-A) sur lesquels s'exécute cette boîte à outils ; elle supporte également les SoCs vision CV186X construits sur les cœurs RISC-V T-Head. Le projet est officiellement maintenu par Sophgo et cible le déploiement sur ces accélérateurs Sophgo propriétaires.
**Équivalent occidental :** ONNX Runtime (Microsoft), TensorFlow Lite / LiteRT (Google), TVM (Apache Software Foundation), MediaPipe (Google)
**Maturité :** Actif (★ 325, 61 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/LLM-TPU
---
