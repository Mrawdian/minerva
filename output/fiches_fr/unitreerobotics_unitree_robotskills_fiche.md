---
## unitreerobotics/unitree_robotskills
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Permettre aux robots humanoïdes et mobiles Unitree (R1-D, R1-7a, G1-D) d'exécuter de manière autonome des tâches complexes de manipulation et de navigation en composant des agents basés sur LLM avec des primitives de contrôle robotique de bas niveau, sans nécessiter d'entraînement de modèle spécifique à la tâche ou de collecte de données.
**Comment ça marche :** Une compétence (skill) se compose d'une spécification Markdown (SKILL.md) définissant la sémantique des tâches, les signatures des outils et les réponses LLM attendues, plus du code Python implémentant ces outils (contrôle de préhenseur, inférence de vision, planification de mouvement). Un agent LLM externe (Claude, GPT, DeepSeek, Qwen) appelle les outils de la compétence ; les modules de compétence interfacent les robots Unitree via le middleware DDS unitree_sdk2. Seize compétences publiées couvrent la navigation, la manipulation (peinture, assemblage, rangement, pliage) et le contrôle d'bras en temps réel sur le humanoïde R1-D à deux bras, la plateforme bras sept-DOF R1-7a et la base mobile G1-D.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) fabrique des robots humanoïdes (H1, G1), des bases mobiles (Go2, B2) et des bras dextres (Z1). Cette plateforme est une bibliothèque de compétences première partie pour les robots propres d'Unitree et ne cible pas les plateformes tierces.
**Équivalent occidental :** Isaac Lab (NVIDIA), LeRobot (Hugging Face)
**Maturité :** Actif (★ 370, 47 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_robotskills
---
