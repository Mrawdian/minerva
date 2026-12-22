---
## unitreerobotics/Unitree-Motor-Assistant
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 59/100
**Problème résolu :** Fournit un assistant GUI basé sur Windows pour le débogage, la configuration et les tests des modèles de moteurs Unitree (J288, S288, IM6014) via communication série, éliminant le besoin d'implémentations de protocoles bas niveau personnalisées lors du développement.
**Comment ça marche :** Application de bureau écrite en C++ utilisant le framework Qt 6.6.3, liée dynamiquement aux bibliothèques Qt sous LGPLv3. Communique avec les moteurs Unitree via port série (RS-232/RS-485 ou adaptateurs USB). L'outil enveloppe les commandes de débogage du micrologiciel moteur et les opérations d'ajustement des paramètres dans une interface graphique ; les détails exacts du protocole et l'architecture ne sont pas divulgués dans le README, les utilisateurs étant dirigés vers la documentation d'assistance pour plus de détails.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1) et des actionneurs (J288, S288, IM6014) ; cet assistant moteur est un outil de débogage propriétaire de première partie pour la gamme de produits actuateurs propriétaires d'Unitree.
**Équivalent occidental :** Maxon EPOS Studio (Maxon Motor), ODrive GUI (ODrive Robotics), DYNAMIXEL Wizard 2.0 (Robotis) — tous des outils de bureau pour l'ajustement des paramètres et les diagnostics des moteurs/actionneurs.
**Maturité :** Actif (★ 2, 3 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/Unitree-Motor-Assistant
---
