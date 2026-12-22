---
## sophgo/torch-tpu
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 36/100
**Problème résolu :** Permettre aux modèles PyTorch d'exécuter l'inférence sur les dispositifs TPU Sophgo (séries BM1684/BM1684X/BM1688/SG2260) via une extension PyTorch supportant les modes d'exécution JIT et eager, avec intégration pour les frameworks d'entraînement distribué comme DeepSpeed et Megatron.
**Comment ça marche :** Torch-TPU est une extension PyTorch (backend C++) qui mappe les opérations PyTorch sur le matériel TPU Sophgo. Le runtime inclut un mode compilateur JIT (SG2260 uniquement) et un chemin d'exécution eager ; il s'intègre avec DeepSpeed Zero Stage 1/2 et Megatron tensor parallelism pour l'entraînement de grands modèles comme Qwen2. La construction dépend des dépôts tpuv7-runtime, firmware TPU1686 et tpu-train ; déploiement via des wheels installables par pip dans un conteneur Docker. Le matériel cible est les TPUs Sophgo SG2260 et BM1686 hérités.
**Spécificité chinoise :** Sophgo (算能科技), une fabless company basée à Shanghai, fabrique les BM1684/BM1684X/BM1688 et les SoCs TPU/vision de la série SG. Cette extension cible les lignes de TPU d'inférence et d'entraînement de Sophgo, permettant l'exécution de charges de travail PyTorch sur le silicium Sophgo.
**Équivalent occidental :** PyTorch Neuron (AWS Trainium/Inferentia), TensorRT (NVIDIA), TVM (Apache), Intel OpenVINO
**Maturité :** Expérimental (★ 14, mis à jour 2026-01)
**Langue :** Anglais
**GitHub :** https://github.com/sophgo/torch-tpu
---
