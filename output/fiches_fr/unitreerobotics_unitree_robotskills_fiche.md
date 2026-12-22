---
## unitreerobotics/unitree_robotskills
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 77/100
**Problème résolu :** Permettre aux robots humanoïdes et quadrupèdes Unitree d'effectuer des tâches de manipulation et de navigation complexes en intégrant des agents basés sur des modèles de langage avec des API de contrôle de robot en temps réel, éliminant le besoin de collecte de données par tâche ou d'ajustement de modèle.
**Comment ça marche :** Une skill consiste en un fichier de description de tâche (SKILL.md) et du code Python exposant des fonctions d'outils qu'un agent LLM peut appeler. Chaque skill encapsule unitree_sdk2 (le SDK propriétaire d'Unitree utilisant DDS/CycloneDDS pour le contrôle du robot) pour envoyer des commandes de mouvement aux humanoïdes R1-D, R1-7a ou G1-D et aux quadrupèdes G1-D. Le framework est agnostique du modèle : les utilisateurs connectent n'importe quel harnais d'agent (Codex, Claude Code, DeepSeek-Harness) aux skills, et l'agent orchestre les actions du robot. Les skills sont écrites en Python et testées sur des robots physiques.
**Spécificité chinoise :** Unitree Robotics (宇树科技, Hangzhou) développe les robots humanoïdes R1-D, R1-7a et G1-D et le quadrupède B2, tous contrôlés via le SDK propriétaire unitree_sdk2 de l'entreprise et le middleware DDS.
**Équivalent occidental :** PyRobot (Facebook/Meta), Stretch-ROS (Hello Robot), Mobile-Manipulation-Kit (CMU), Aucun — la plupart des SDK de manipulation de robots occidentaux n'intègrent pas nativement les agents LLM pour l'exécution de tâches zéro-shot à ce niveau d'intégration.
**Maturité :** Actif (★ 370, 47 forks, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/unitree_robotskills
---
