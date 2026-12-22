---
## unitreerobotics/unitree-motor-debugging-assistant
**Type :** Tool
**Domaine :** Robotique
**Score de pertinence :** 60/100
**Problème résolu :** Fournir une interface graphique de bureau Windows pour le débogage en temps réel, l'inspection d'état et la configuration des actionneurs Unitree GO-M8010-6, incluant le contrôle du couple/vitesse/position, l'ajustement des paramètres (kp, kd), les mises à jour du firmware et la gestion des identifiants.
**Comment ça marche :** Application de bureau basée sur Electron (interface utilisateur) communiquant via HTTP et WebSocket vers un service backend local (server.exe) s'exécutant sur Windows. Le backend gère la communication série avec le moteur GO-M8010-6, la télémétrie en temps réel (couple du rotor, vitesse, position, température, état d'erreur), l'envoi de commandes et le flashage du firmware. Les modifications de configuration et les journaux sont stockés dans le répertoire Windows %APPDATA%.
**Spécificité chinoise :** Construit et distribué par Unitree Robotics (Hangzhou), un fabricant leader de robots quadrupèdes et humanoïdes ; cet outil est spécifique à leur actionneur propriétaire GO-M8010-6 utilisé sur toutes leurs plates-formes de robots (Go2, B2, H1, G1).
**Équivalent occidental :** Aucun — les interfaces graphiques de débogage spécifiques aux fournisseurs de moteurs sont rarement en open-source dans l'écosystème occidental ; des outils commerciaux comparables existent de Maxon (EPOS Studio) et Elmo (Whispergate), mais pas d'équivalent open-source direct.
**Maturité :** Actif (★ 5, 1 forks, mis à jour 2026-07)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree-motor-debugging-assistant
---
