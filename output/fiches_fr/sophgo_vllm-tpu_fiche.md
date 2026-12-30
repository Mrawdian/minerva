---
## sophgo/vllm-tpu
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 43/100
**Problème résolu :** Portage du framework d'inférence de grands modèles de langage vLLM pour fonctionner sur l'unité de traitement tenseur SG2260 de Sophgo, permettant le déploiement de LLM (Llama, Qwen, DeepSeek) avec quantification et support multi-puce sur les TPU Sophgo.
**Comment ça marche :** Fork de vLLM v0.11.0 adaptée pour s'exécuter sur le matériel TPU Sophgo SG2260. Supporte les modes d'inférence C-model (CPU) et device (TPU) via les paquets Torch-TPU wheel ; gère la réorganisation des poids de modèle pour les variantes quantifiées (w4a16, FP8, BF16, FP16). Déploiement via conteneurs Docker avec mappage d'exécution sur la pile de pilotes/runtime tpuv7 ; supporte les topologies multi-puce via la configuration de la variable d'environnement CHIP_MAP. Pour l'image Docker, le pilote et le runtime, le README renvoie à un serveur FTP sur une adresse IP privée (172.28.141.89) : l'installation ne peut donc pas être suivie telle quelle hors du réseau de Sophgo.
**Spécificité chinoise :** Sophgo (算能科技), concepteur de puces fabless basé à Pékin, produit l'unité de traitement tenseur SG2260 ; ce dépôt cible la plateforme d'inférence accélérée par TPU de Sophgo comme cible matérielle principale, s'intégrant à l'écosystème propriétaire de pilotes et runtime tpuv7 de Sophgo.
**Équivalent occidental :** TensorRT-LLM (NVIDIA), DeepSpeed-MII
**Maturité :** Expérimental (★ 10, 1 forks, mis à jour 2025-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/vllm-tpu
---
