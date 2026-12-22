---
## sophgo/tpu-mlir
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 70/100
**Problème résolu :** Convertir les réseaux de neurones entraînés (PyTorch, ONNX, TFLite, Caffe) en binaires bmodel optimisés pour l'exécution sur les SoC TPU d'inférence Sophgo. Fournir un pipeline de compilateur unifié basé sur MLIR avec quantification intégrée (INT8, BF16, F16, F32), calibration, pass-through AWQ/GPTQ et outils de déploiement spécifiques aux LLM.
**Comment ça marche :** TPU-MLIR est un compilateur de réseaux de neurones basé sur MLIR qui accepte les modèles de plusieurs frameworks et les abaisse via deux dialectes (Top IR, TPU IR) pour générer des fichiers bmodel. Écrit en C++ avec des liaisons Python, il est fourni sous forme d'image Docker (sophgo/tpuc_dev) contenant l'environnement de compilation et les wheels Python préconstruites pour Python ≥3.10. Il supporte les SoC TPU BM1684/BM1684X/BM1688 de Sophgo (cœurs ARM Cortex-A) et inclut des outils pour la conversion de modèles (model_transform.py), la compilation de LLM (llm_convert.py avec intégration HuggingFace), la calibration de quantification, la validation de précision et un simulateur.
**Spécificité chinoise :** Sophgo (Pékin, fabless) a conçu ce compilateur spécifiquement pour ses SoC TPU d'inférence BM168x. La chaîne d'outils cible le déploiement end-to-end des LLM (Qwen, MiniCPM-V) et des modèles de vision (YOLOv5) sur les accélérateurs Sophgo, répondant au goulot d'étranglement de l'inférence de l'écosystème chinois du matériel IA.
**Équivalent occidental :** Chaîne d'outils TensorFlow Lite (Google), Compilateur PyTorch AOT (Meta), pile de compilateur TVM (Apache Software Foundation), ONNX Runtime (Microsoft)
**Maturité :** Stable (★ 1037, 234 forks, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/sophgo/tpu-mlir
---
