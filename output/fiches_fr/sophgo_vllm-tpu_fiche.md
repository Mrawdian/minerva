---
## sophgo/vllm-tpu
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 43/100
**Problème résolu :** Portage du framework d'inférence de grands modèles de langage vLLM pour exécuter des LLM quantifiés et en précision complète (Llama, Qwen, DeepSeek) sur l'accélérateur TPU Sophon SG2260 de Sophgo, avec support de la quantification FP16, BF16, FP8 et 4-bit.
**Comment ça marche :** Fork de vLLM v0.11.0 adapté au backend TPU de Sophgo via le driver et runtime tpuv7 (Linux x86-64). Supporte à la fois les modes d'inférence C-model (émulation CPU avec accélération oneDNN) et device sur TPU SG2260. Inclut le cache de réorganisation des poids de modèle et le déploiement Docker avec mappage de mémoire partagée et de périphérique. Les modèles sont téléchargés depuis HuggingFace/ModelScope ; le serveur d'inférence s'exécute sur le port 8080.
**Spécificité chinoise :** Sophgo (Beijing, fabless) a conçu le SoC TPU d'inférence SG2260 comme une évolution de ses TPU de la série BM. Ce portage permet à l'accélérateur de Sophgo d'exécuter les charges de travail LLM courantes via l'API de service de vLLM.
**Équivalent occidental :** TensorRT-LLM (NVIDIA), Ollama (Jared Kaplan et al.)
**Maturité :** Expérimental (★ 10, 1 forks, mis à jour 2025-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/vllm-tpu
---
