---
## kendryte/nncase
**Type :** Tool
**Domaine :** Edge AI
**Score de pertinence :** 81/100
**Problème résolu :** Compiler des modèles d'apprentissage profond en code optimisé pour les accélérateurs de réseaux de neurones KPU de Canaan (K210, K230), en abstraisant l'ensemble d'instructions spécifique à l'accélérateur et les contraintes de mémoire du développeur de modèles.
**Comment ça marche :** nncase est un compilateur de réseaux de neurones qui accepte des modèles entraînés (ONNX, TensorFlow, etc.), effectue l'optimisation de graphes et la quantification, et génère des binaires exécutables KPU. Il est écrit principalement en C++ avec des liaisons Python. Il supporte K210 (double cœur RV64 avec KPU) et K230 (cœurs T-Head C908 avec KPU). Le compilateur peut être installé via pip ou compilé à partir des sources en utilisant CMake. Une API Python et des exemples basés sur Jupyter sont fournis pour les flux de travail de compilation de modèles.
**Spécificité chinoise :** nncase est maintenu par Canaan Inc. (嘉楠科技), qui conçoit les SoCs IA en périphérie K210 et K230. Le compilateur cible l'accélérateur KPU propriétaire de Canaan (intégré aux K210 et K230), ce qui en fait le chemin de déploiement de modèles natif pour ces puces de marque Kendryte utilisées dans les applications de vision par ordinateur et d'IA en périphérie chinoises.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), Apache TVM (Apache Software Foundation)
**Maturité :** Stable (★ 907, 212 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/kendryte/nncase
---
