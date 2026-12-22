---
## alibaba/MNNKit
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 48/100
**Problème résolu :** Fournir des modèles d'IA préconstruits et prêts pour la production ainsi que des kits SDK pour des tâches courantes de vision mobile (détection de visage, reconnaissance de geste, segmentation de portrait) s'exécutant sur le moteur d'inférence MNN, éliminant le besoin pour les développeurs d'entraîner ou d'optimiser eux-mêmes les modèles.
**Comment ça marche :** MNNKit est une collection de kits SDK Android/iOS publiés via Maven Central (Android) et CocoaPods (iOS), encapsulant chacun un modèle d'apprentissage profond pré-entraîné exécuté par le moteur MNN. Les kits SDK gèrent le prétraitement des images (rotation/normalisation), l'inférence de modèle sur l'appareil mobile sans dépendance de backend, et la transformation de coordonnées pour le rendu des résultats à l'écran. iOS 8.0+ et Android sont pris en charge ; le code source des applications de démonstration est fourni sur GitHub.
**Spécificité chinoise :** MNNKit est développé par l'équipe technologique Taobao d'Alibaba et packagise des modèles entraînés sur les charges de travail de production d'Alibaba (par exemple, l'événement de vente au détail Double Eleven). Le moteur MNN, le runtime d'inférence sous-jacent, est la plateforme d'inférence mobile/edge propre d'Alibaba.
**Équivalent occidental :** TensorFlow Lite (Google), ONNX Runtime (Microsoft), CoreML (Apple)
**Maturité :** Expérimental (mis à jour 2025-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNNKit
---
