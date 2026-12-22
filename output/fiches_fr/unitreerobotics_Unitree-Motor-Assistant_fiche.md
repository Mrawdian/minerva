---
## unitreerobotics/Unitree-Motor-Assistant
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 59/100
**Problème résolu :** Fournir un outil de débogage et de configuration pour poste de travail Windows pour les contrôleurs de moteur Unitree (J288, S288, IM6014). Permet aux utilisateurs de tester les paramètres moteur, surveiller la télémétrie en temps réel et configurer le micrologiciel sans intégration dans un système robotique complet.
**Comment ça marche :** Application de poste de travail basée sur Qt 6.6.3 (interface graphique) qui communique avec les moteurs Unitree via des protocoles série ou CAN/USB. Établit des liaisons dynamiques avec les bibliothèques Qt sous LGPLv3 ; le code de l'application lui-même est sous licence BSD 3-Clause. Aucune dépendance de cadre de robotique mentionnée ; cible Windows uniquement. Le code source des dépendances Qt (qtbase, qtserialport) est fourni via le dépôt officiel en amont.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1) et leurs actionneurs associés ; cet outil est un utilitaire de débogage complémentaire pour les contrôleurs de moteur propriétaires d'Unitree utilisés sur ces plates-formes.
**Équivalent occidental :** Aucun — une interface graphique de réglage de moteur asservi en boucle fermée est spécifique au fournisseur ; les fabricants de robots occidentaux (Boston Dynamics, Clearpath) ne publient pas d'outils équivalents autonomes d'étalonnage de moteur.
**Maturité :** Actif (★ 2, 3 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/Unitree-Motor-Assistant
---
