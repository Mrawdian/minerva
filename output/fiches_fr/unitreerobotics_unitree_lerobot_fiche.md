---
## unitreerobotics/unitree_lerobot
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 76/100
**Problème résolu :** Activer l'entraînement et le déploiement de politiques d'apprentissage par imitation pour les robots bimanuels Unitree (G1, Dex1, Dex3) en utilisant le framework LeRobot ; convertir les formats de jeux de données propriétaires Unitree au standard LeRobot v3.0 et valider les modèles sur du matériel physique.
**Comment ça marche :** Une branche du framework LeRobot de HuggingFace (pile d'entraînement d'apprentissage par imitation basée sur Python utilisant PyTorch) intégrée avec le SDK Unitree pour la communication avec les robots via DDS. Le dépôt fournit : (1) un pipeline d'entraînement LeRobot adapté pour l'humanoïde G1 Unitree avec mains dextères duales, (2) des outils de conversion de jeux de données pour mapper les journaux de téléopération Unitree au format LeRobot v3.0, (3) un module de vérification d'inférence robot réel (eval_robot) pour le déploiement de modèles. Les politiques supportées incluent PI05 et GROOT. Les dépendances incluent PyTorch, transformers (HuggingFace) et unitree_sdk2_python pour le contrôle robot basé sur DDS.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique l'humanoïde G1 et les mains dextères Dex1/Dex3 (actionneurs et capteurs conçus en interne) ; ce dépôt comble le fossé entre leurs formats de données de téléopération propriétaires et leurs API de contrôle robot vers un framework d'entraînement open-source.
**Équivalent occidental :** PyBullet avec modules d'apprentissage par imitation (NVIDIA/open-source), Dreamer v2 (Google), pile d'entraînement Mobile ALOHA (Lowe et al./open-source)
**Maturité :** Stable (★ 797, 147 forks, mis à jour 2026-05)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_lerobot
---
