---
## unitreerobotics/unitree_sdk2_rs
**Type :** Library
**Domaine :** Robotique
**Score de pertinence :** 51/100
**Problème résolu :** Fournir des liaisons de langage Rust pour le SDK C++ officiel unitree_sdk2 d'Unitree, permettant aux développeurs d'écrire du code de contrôle de robots en Rust tout en maintenant la compatibilité du protocole filaire avec le système de messagerie basé sur DDS utilisé sur les robots Unitree actuels (Go2, B2, H1, G1).
**Comment ça marche :** La crate encapsule la bibliothèque unitree_sdk2 C++ via un pont FFI cxx, exposant des APIs idiomatiques Rust pour les types de messages DDS (générés à partir des fichiers .msg), les canaux pub/sub et les clients/serveurs RPC. La configuration de compilation permet aux utilisateurs de pointer vers une copie locale du SDK, une URL Git personnalisée ou de récupérer le référentiel officiel ; la crate est livrée avec des bibliothèques C++ précompilées. Le transport sous-jacent et la sérialisation des messages (format filaire CDR) restent identiques au SDK C++, garantissant l'interopérabilité avec d'autres programmes basés sur le SDK sur le robot.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1) qui communiquent exclusivement via le framework DDS unitree_sdk2 ; cette liaison Rust permet aux développeurs de cibler la plateforme actuelle de robots Unitree dans un langage compilé alternatif.
**Équivalent occidental :** Bibliothèques clientes ROS 2 (Open Robotics), liaisons LCM pour les langages non-C++ (MIT), Spot SDK (Boston Dynamics)
**Maturité :** Actif (★ 6, 2 forks, mis à jour 2026-09)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2_rs
---
