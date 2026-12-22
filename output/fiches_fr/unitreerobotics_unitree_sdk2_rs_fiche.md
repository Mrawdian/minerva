---
## unitreerobotics/unitree_sdk2_rs
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 51/100
**Problème résolu :** Fournir une interface Rust pour le SDK2 officiel d'Unitree (originellement en C++) permettant de communiquer avec les robots Unitree actuels (Go2, B2, H1, G1) via pub/sub DDS et RPC sans réécrire les liaisons ni porter la bibliothèque C++.
**Comment ça marche :** La crate encapsule unitree_sdk2 (C++) en utilisant le pont cxx, exposant les types de messages DDS générés à partir des définitions .msg, les API Publisher/Subscriber, et les stubs RpcClient/RpcServer. Aucune compilation du SDK C++ n'est requise—les bibliothèques précompilées sont fournies avec la crate. Les variables d'environnement au moment de la compilation permettent de pointer vers un checkout local ou distant de unitree_sdk2 ; l'interopérabilité avec d'autres programmes basés sur unitree_sdk2 est préservée grâce au format de fil CDR identique et aux types de messages. Les plates-formes prises en charge sont déterminées par l'upstream unitree_sdk2 (Rust ajoute une couche supplémentaire sans restreindre les cibles matérielles).
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes (Go2, B2) et des humanoïdes (H1, G1) qui communiquent exclusivement via unitree_sdk2 sur DDS ; cette liaison Rust permet le développement natif en Rust sur ces plates-formes.
**Équivalent occidental :** ROS 2 Client Library for Rust (Open Robotics), Spot SDK (Boston Dynamics)
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_rs
---
