---
## unitreerobotics/unitree_dex5s_pen_spin
**Type :** Application
**Domaine :** Robotique
**Score de pertinence :** 62/100
**Problème résolu :** Entraîner une main robotique dextère (Unitree Dex5s) à effectuer des rotations dynamiques de stylo via apprentissage par renforcement en utilisant un modèle mondial différentiable (SuperMimic), comblant la prédiction en simulation et le déploiement en conditions réelles avec optimisation de politique consciente du contact.
**Comment ça marche :** Le projet utilise NVIDIA Isaac Lab 3.0 avec le moteur physique Newton pour la simulation accélérée par GPU; un modèle mondial différentiable apprend les dynamiques de contact main–stylo et la prédiction de mouvement à partir de trajectoires. La politique de contrôle est entraînée via apprentissage par renforcement avec apprentissage progressif, récompenses de contact et randomisation. Le déploiement utilise la perception RGB-D sans marqueurs (RealSense D435) avec SAM et FoundationPose pour l'estimation d'état en conditions réelles. La base de code est en Python, nécessite CUDA 13.0 et Linux, et inclut les scripts d'entraînement et d'évaluation.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique la main Dex5s comme effecteur terminal dextère à 22 articulations pour la manipulation robotique; ce référentiel démontre un pipeline complet d'entraînement RL et de déploiement spécifique aux capacités matérielles d'Unitree et à la dynamique des actionneurs de la main.
**Équivalent occidental :** Isaac Gym (NVIDIA), Mobile ALOHA (Stanford) — frameworks d'apprentissage robotique qui combinent la simulation, les modèles mondiaux et le transfert en conditions réelles via la perception basée sur la vision
**Maturité :** Actif (★ 17, 1 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_dex5s_pen_spin
---
