---
## unitreerobotics/unitree-motor-debugging-assistant
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 60/100
**Problème résolu :** Fournir une interface graphique Windows pour l'accordage en temps réel, les diagnostics et la gestion du micrologiciel des actionneurs moteurs Unitree GO-M8010-6 via communication série.
**Comment ça marche :** Application de bureau basée sur Electron (interface multilingue CN/EN) associée à un service backend local (server.exe) fonctionnant sous Windows. Le frontend communique avec le backend via HTTP et WebSocket sur localhost:26565. Prend en charge l'affichage de la télémétrie en temps réel (ID moteur, mode, couple, vitesse, position, température, état d'erreur), l'entrée de paramètres (couple/vitesse/position cible, gains de contrôle kp/kd, fréquence de communication) et les outils de configuration (requête/modification d'ID, mise à jour du micrologiciel à partir de fichiers .bin, contrôle de l'étalonnage automatique, effacement d'erreurs, journalisation). Journaux écrits dans %APPDATA%\unitree-motor-debugging-assistant\logs\.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes et humanoïdes (Go2, B2, H1, G1) et leurs propres actionneurs ; cet outil est un assistant de débogage propriétaire pour le moteur GO-M8010-6 intégré dans la plateforme robotique Unitree.
**Équivalent occidental :** Interfaces graphiques de contrôle moteur ROS (par exemple, greffons rqt d'Open Robotics), outils d'accordage moteur du fabricant (par exemple, MAXON EPOS Studio, logiciel de mise en service Maxon motor)
**Maturité :** Actif (★ 5, 1 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree-motor-debugging-assistant
---
