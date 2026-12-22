---
## alibaba/MNNKit
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 48/100
**Problème résolu :** Fournir des modèles de vision par ordinateur et de reconnaissance faciale/gestuelle pré-entraînés et prêts pour la production sous forme de SDK Android/iOS, éliminant le besoin pour les développeurs d'intégrer directement des modèles d'apprentissage profond ou le moteur d'inférence MNN.
**Comment ça marche :** MNNKit encapsule MNN (moteur d'inférence mobile d'Alibaba) avec des API haut niveau pour la détection faciale, la reconnaissance gestuelle et la segmentation de portrait. Les SDK sont distribués via Maven (Android, Gradle) et CocoaPods (iOS, cible iOS 8.0 minimum). La logique centrale gère la transformation de coordonnées (paramètres inAngle/outAngle) pour concilier l'orientation du capteur de caméra avec les conventions d'entraînement du modèle ML et le rendu d'écran. L'inférence s'exécute sur l'appareil ; le moteur d'exécution sous-jacent est MNN, qui est le propre moteur d'Alibaba.
**Spécificité chinoise :** MNNKit est la série SDK de production d'Alibaba provenant de son équipe technologique Taobao, éprouvée lors de grandes campagnes internes (par exemple Singles' Day / 双十一). Elle cible les applications mobiles Android et iOS et exploite MNN, le propre moteur d'inférence edge d'Alibaba.
**Équivalent occidental :** TensorFlow Lite (Google), MediaPipe (Google), CoreML (Apple)
**Maturité :** Expérimental (mis à jour 2025-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNNKit
---
