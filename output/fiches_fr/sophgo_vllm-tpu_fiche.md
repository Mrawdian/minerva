---
## sophgo/vllm-tpu
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 43/100
**Problème résolu :** Activer l'inférence de grands modèles de langage (LLaMa, Qwen, DeepSeek) sur l'accélérateur TPU Sophon SG2260 de Sophgo en adaptant vLLM v0.11.0 pour supporter le backend TPU propriétaire et les schémas de quantification (w4a16, FP8, BF16).
**Comment ça marche :** Fork de vLLM qui intègre la bibliothèque runtime TPU de Sophgo (tpuv7-driver, tpuv7-runtime) pour l'inférence de modèles sur la puce SG2260. Supporte à la fois les modes d'exécution Cmodel (simulation basée sur CPU via oneDNN) et Device (accès direct au matériel TPU). Fournit des images Docker avec environnements pré-construits, cache de réorganisation des poids de modèles et mappage de topologie multi-puce (c2c). Écrit en Python (base vLLM) avec liaisons C++ au SDK TPU. Les architectures LLM testées incluent Llama, Qwen, DeepSeek et variantes multimodales (LLaVa, Qwen-VL).
**Spécificité chinoise :** Sophgo (算能科技), une fabless chinoise, conçoit les SoC TPU d'inférence Sophon BM1684/BM1684X/BM1688 et l'accélérateur SG2260 ciblé par ce projet. Le référentiel regroupe des modèles provenant de communautés chinoises (ModelScope, Gitee AI) et inclut des optimisations pour les formats de quantification couramment déployés dans l'écosystème Qwen d'Alibaba et Baidu.
**Équivalent occidental :** vLLM (Meta), TensorRT-LLM (NVIDIA), Ollama (open-source)
**Maturité :** Expérimental (★ 10, 1 forks, mis à jour 2025-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/vllm-tpu
---
