---
## sophgo/TPU-Megatron-Patch
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 53/100
**Problème résolu :** Activer l'entraînement distribué efficace de grands modèles de langage (LLMs) et de modèles de langage visuel (VLMs) sur le matériel TPU Sophgo en adaptant le framework Megatron-LM, réduisant le temps d'entraînement par rapport aux frameworks d'apprentissage profond standard sur les accélérateurs TPU.
**Comment ça marche :** TPU-Megatron-Patch est un toolkit d'entraînement qui encapsule Megatron-LM (le framework d'entraînement distribué de Meta) avec des optimisations pour les SoCs TPU/vision BM168x et SG200x de Sophgo. Écrit en Python, il dépend de torch_tpu (backend PyTorch TPU de Sophgo) et du sous-module Megatron-LM. Supporte actuellement le fine-tuning Qwen2-7B sur les TPUs Sophgo via des conteneurs Docker ; construit sur Pai-Megatron-Patch d'Alibaba comme base upstream.
**Spécificité chinoise :** Sophgo est une fabless company basée à Shanghai qui fabrique les TPUs d'inférence BM1684/BM1684X/BM1688 et les SoCs vision CV180x/CV181x/SG200x avec des cœurs RISC-V T-Head C906 ou ARM Cortex-A. Ce toolkit cible directement le matériel TPU Sophgo pour l'accélération de l'entraînement de modèles.
**Équivalent occidental :** Megatron-LM (Meta), DeepSpeed (Microsoft), NVidia NeMo
**Maturité :** Expérimental (mis à jour 2024-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/TPU-Megatron-Patch
---
