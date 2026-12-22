---
## sophgo/tpu-mlir
**Type :** Tool
**Domaine :** Embarqué / Edge AI
**Score de pertinence :** 70/100
**Problème résolu :** Convertir des réseaux de neurones pré-entraînés depuis PyTorch, ONNX, TFLite et Caffe en binaires bmodel optimisés pour les TPU Sophgo, avec quantification intégrée (INT8/F16/BF16), calibrage et pipelines de compilation spécifiques aux LLM (séparation préfill/décode avec mise en cache KV d'historique optionnelle).
**Comment ça marche :** Compilateur frontal basé sur MLIR qui accepte des modèles provenant des frameworks courants, les abaisse via des dialectes personnalisés (Top, Tpu), applique les réécrits de motifs et la planification mémoire par groupe de couches, puis génère des flux d'instructions TPU. Implémenté en C++ et Python ; repose sur l'infrastructure LLVM/MLIR. Fournit llm_convert.py pour la conversion de LLM HuggingFace, model_transform.py pour les modèles de vision, model_runner pour la validation de l'inférence, et une boîte à outils simulateur/visualiseur. Cible les architectures TPU Sophgo (bm1684x cité dans les exemples).
**Spécificité chinoise :** Développé par Sophgo, un fournisseur de semi-conducteurs chinois spécialisé dans les accélérateurs IA et la conception de TPU. Aucune conformité avec les normes techniques chinoises mentionnée ; les liens sont d'ordre organisationnel plutôt que spécifiques à l'écosystème.
**Équivalent occidental :** TVM (Apache), infrastructure de compilateur LLVM/MLIR (Fondation LLVM), chaîne d'outils TensorFlow Lite (Google)
**Maturité :** Stable (★ 1037, 234 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/tpu-mlir
---
