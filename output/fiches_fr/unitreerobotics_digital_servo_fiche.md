---
## unitreerobotics/digital_servo
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir des implémentations de référence pour contrôler les actionneurs servomoteurs articulaires sans balais J288/S288 d'Unitree sur un bus TTL semi-duplex, avec des exemples de communication basés sur PC (Python) et embarqués (STM32).
**Comment ça marche :** Le dépôt contient deux implémentations indépendantes du même protocole de communication : un terminal série interactif Python pour les tests et le débogage sur PC, et un projet Keil MDK basé sur HAL STM32F413RGT6 pour l'intégration embarquée. Le protocole utilise TTL semi-duplex à 6 Mbps avec des paquets de contrôle de 20 octets et des paquets de rétroaction de 26 octets, tous deux avec des sommes de contrôle CRC32 ; le format de paquet fixe et les formules de conversion flottant-fixe sont documentés dans `specs/protocol.md`. Les identifiants de bus vont de 0 à 15, 15 étant l'adresse de diffusion. Le code est fourni pour la recherche non commerciale, l'éducation et le bricolage ; la production commerciale en série demande une autorisation formelle d'Unitree.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des actionneurs servomoteurs sans balais et des systèmes robotiques ; ce dépôt fournit des exemples de communication officiels pour leur gamme de produits servomoteurs numériques J288/S288.
**Équivalent occidental :** Interfaces de pilote moteur ROS (Open Robotics), exemples Arduino/PlatformIO Motor Shield, exemples de servomoteur STM32Cube (STMicroelectronics)
**Maturité :** Actif (★ 9, 3 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/digital_servo
---
