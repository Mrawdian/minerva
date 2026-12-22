---
## unitreerobotics/unitree-motor-debugging-assistant
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 60/100
**Problème résolu :** Fournir une interface graphique de bureau Windows pour l'accordage en temps réel, les diagnostics et les mises à jour de micrologiciel des actionneurs moteurs Unitree GO-M8010-6. Permet l'ajustement des paramètres moteur (couple, vitesse, position, gains de contrôle) et la surveillance de l'état sans outils en ligne de commande.
**Comment ça marche :** Application de bureau basée sur Electron (Windows uniquement) avec un serveur backend HTTP/WebSocket local (server.exe) communiquant via port série avec le moteur. L'interface utilisateur du frontend écrite en JavaScript/HTML affiche la télémétrie en temps réel (couple du rotor, vitesse, position, température, drapeaux d'erreur) et accepte les entrées de l'opérateur pour les commandes de contrôle moteur. Les outils de configuration supportent les requêtes d'ID, la récupération de mode, le flashage de micrologiciel (fichiers .bin) et l'étalonnage automatique. Les journaux sont écrits dans %APPDATA%\unitree-motor-debugging-assistant\logs\.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des actionneurs et des robots quadrupèdes/humanoïdes ; cet outil est conçu spécifiquement pour l'actionneur moteur GO-M8010-6, un composant central des systèmes de locomotion d'Unitree (robots Go2, B2, H1, G1).
**Équivalent occidental :** Aucun — les outils d'interface graphique spécifiques au fournisseur de moteur sont rarement mis en open-source par les entreprises de robotique occidentales ; des outils fermés comparables existent auprès des fabricants de moteurs industriels (Maxon, Faulhaber), mais aucun équivalent open-source direct.
**Maturité :** Actif (★ 5, 1 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree-motor-debugging-assistant
---
