---
## sophgo/torch-tpu
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 36/100
**Problème résolu :** Permettre l'exécution de modèles PyTorch sur les accélérateurs TPU Sophgo en fournissant une extension PyTorch avec les modes d'exécution JIT et eager, supportant l'entraînement distribué via DeepSpeed et Megatron sur du matériel TPU.
**Comment ça marche :** Torch-TPU est une extension C++ PyTorch qui enveloppe les API du runtime TPU Sophgo. Elle supporte à la fois les modes d'exécution JIT et eager pour l'inférence et l'entraînement de modèles. Le projet s'intègre avec DeepSpeed (Zero Stage 1/2 avec offloading CPU) et le parallélisme tensoriel Megatron pour les charges de travail distribuées sur les accélérateurs SG2260 et TPU1686. Le développement nécessite de construire du code d'extension C++ aux côtés des kernels du firmware TPU ; déploiement via wheel installable par pip.
**Spécificité chinoise :** Sophgo (算能科技), une fabless chip company basée à Pékin, conçoit des accélérateurs d'inférence TPU (série BM1684/BM1684X/BM1688) et des SoCs serveur SG2260. Ce référentiel cible l'ensemble d'instructions TPU propriétaire de Sophgo et la pile runtime, permettant l'exécution de modèles sur les accélérateurs IA de Sophgo.
**Équivalent occidental :** Backend PyTorch CUDA (NVIDIA), Intel Extension for PyTorch (Intel), Habana Synapse (Habana Labs)
**Maturité :** Expérimental (★ 14, mis à jour 2026-01)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/torch-tpu
---
