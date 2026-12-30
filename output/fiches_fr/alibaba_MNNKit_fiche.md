---
## alibaba/MNNKit
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 48/100
**Problème résolu :** Fournir des modèles d'IA pré-entraînés et prêts pour la production (détection de visage, reconnaissance de gestes manuels, segmentation de portrait) packagés sous forme de SDK mobiles pour Android et iOS, éliminant le besoin pour les développeurs d'entraîner ou d'optimiser eux-mêmes les modèles. Exécuter l'inférence sur appareil via le moteur MNN sans dépendance cloud.
**Comment ça marche :** MNNKit est une collection de SDK spécifiques aux tâches (publiés sous forme de bibliothèques Android AAR et iOS CocoaPods) construits au-dessus de MNN, le moteur d'inférence mobile d'Alibaba. Chaque SDK encapsule un modèle d'apprentissage profond entraîné et gère le prétraitement (correction de rotation via les paramètres inAngle/outAngle), l'inférence et la transformation des coordonnées en coordonnées d'écran. Les implémentations sont en Java (Android) et Objective-C (iOS) ; les dépendances incluent le runtime MNN, les bibliothèques natives Android/iOS et les chaînes d'outils de compilation standard (Gradle, CocoaPods). Aucune architecture CPU spécifique n'est mentionnée ; les cibles de déploiement sont Android 4.1+ (API 16) et iOS 8.0+. Les SDK sont des binaires soumis aux « MNN Kit Terms of Service » d'Alibaba, qui interdisent de les revendre ou de les redistribuer à des fins commerciales, et ils envoient des statistiques d'usage par défaut (un appel d'API les désactive).
**Spécificité chinoise :** Alibaba (Hangzhou) développe MNN et MNNKit dans le cadre de son écosystème technologique Taobao, avec des modèles affinés par l'utilisation à grande échelle en production dans les applications mobiles d'Alibaba et les grands événements commerciaux (par exemple, les ventes du Double Eleven). Les SDK sont distribués via Maven Central, avec un miroir Aliyun pour les utilisateurs en Chine.
**Équivalent occidental :** TensorFlow Lite (Google), MediaPipe, CoreML
**Maturité :** Expérimental (mis à jour 2025-10)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/alibaba/MNNKit
---
