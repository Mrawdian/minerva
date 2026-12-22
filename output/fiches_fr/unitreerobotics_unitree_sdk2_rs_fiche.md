---
## unitreerobotics/unitree_sdk2_rs
**Type :** Library
**Domaine :** Embarqué
**Score de pertinence :** 51/100
**Problème résolu :** Fournir des liaisons Rust à la bibliothèque C++ du SDK Unitree2, permettant au code natif Rust sur les robots quadrupèdes Unitree de publier/s'abonner à des sujets DDS et d'invoquer des procédures RPC en utilisant les mêmes types de messages et format de transfert que le SDK C++ officiel.
**Comment ça marche :** La crate encapsule le SDK C++ officiel unitree_sdk2 via un pont FFI cxx, exposant les types Rust générés à partir des fichiers msgs/*.msg, les modèles Publisher et Subscriber pour la pub/sub DDS, et rpc::RpcClient/rpc::RpcServer pour les RPC synchrones. Elle réutilise les bibliothèques précompilées du SDK C++ et la sérialisation CDR, de sorte que le code Rust interopère directement avec les programmes C++ sur le robot. La configuration de compilation supporte le chemin SDK local ou la récupération via GitHub par variables d'environnement (UNITREE_SDK2_PATH, UNITREE_SDK2_URL).
**Spécificité chinoise :** Unitree Robotics est un fabricant chinois de robots quadrupèdes ; ce SDK est leur couche d'intégration officielle. Aucun lien avec un fournisseur de chipset chinois spécifique, une norme de conformité ou une plateforme cloud n'est évident dans le README.
**Équivalent occidental :** Liaisons Rust ROS2 (via rcl), client Rust Paho MQTT (pour les modèles de pub/sub)
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_rs
---
