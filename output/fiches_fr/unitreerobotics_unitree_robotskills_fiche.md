---
## unitreerobotics/unitree_robotskills [MODIFIÉ]
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Permettre aux robots humanoïdes et quadrupèdes Unitree d'exécuter de manière autonome des tâches de manipulation et navigation de haut niveau en composant des modules de compétence réutilisables qui s'interfacent avec des modèles de langage volumineux et des cadres d'agents, éliminant le besoin de collecte de données par tâche ou de réentraînement du modèle.
**Comment ça marche :** Le dépôt se compose de 16 modules de compétence (chacun contenant une spécification SKILL.md et un code d'implémentation Python/C++) qui exposent les capacités du robot (navigation, vision, contrôle du bras, contrôle de la pince) comme outils appelables pour des agents basés sur LLM (DeepSeek, Claude, GPT, Qwen). Chaque module encapsule le SDK Unitree (unitree_sdk2 sur DDS pour les robots plus récents, unitree_legged_sdk sur UDP pour les plus anciens) et utilise des modèles de vision et des algorithmes de planification pour décomposer les tâches en langage naturel en séquences d'actions primitives du robot. Les compétences sont testées sur les robots humanoïdes Unitree R1-D, bras 7-DOF R1-7a et humanoïde G1-D.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) conçoit et fabrique des robots humanoïdes et quadrupèdes incluant les modèles G1, R1-D et R1-7a ; ce dépôt est la bibliothèque de compétences officielle d'Unitree pour son propre matériel robotique et ses SDK propriétaires.
**Équivalent occidental :** LeRobot (Hugging Face) — cadre d'apprentissage et de contrôle robotique open-source (Hugging Face), Isaac Lab (NVIDIA) — simulation robotique et entraînement de politique pour le matériel supporté par NVIDIA (NVIDIA)
**Maturité :** Actif (★ 371, 47 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_robotskills
---
