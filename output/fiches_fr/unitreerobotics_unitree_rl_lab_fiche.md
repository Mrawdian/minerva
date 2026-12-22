---
## unitreerobotics/unitree_rl_lab
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 76/100
**Problème résolu :** Fournit des environnements d'entraînement par apprentissage par renforcement et des pipelines de déploiement sim-vers-réel pour les robots quadrupèdes et humanoïdes Unitree (Go2, H1, G1-29dof), reliant la simulation IsaacLab au contrôle du matériel réel via communication réseau basée sur UDP.
**Comment ça marche :** Construit sur IsaacLab (framework de simulation NVIDIA) pour l'entraînement de stratégies RL en simulation ; inclut des contrôleurs de robot C++ dans `deploy/robots/` qui se compilent par rapport à unitree_sdk2 et peuvent exécuter des stratégies via Ethernet ; supporte MuJoCo comme backend de physique alternatif pour la validation sim-vers-sim ; les stratégies sont entraînées en Python en utilisant l'interface de type gym d'IsaacLab, puis exportées et exécutées sur le robot via des binaires compilés qui communiquent via des sockets réseau.
**Spécificité chinoise :** Hébergé sur Gitee/GitHub par unitreerobotics ; aucune spécificité chinoise particulière au-delà de l'auteur.
**Équivalent occidental :** OpenAI Gym + Ray RLlib (baselines RL open-source), NVIDIA Isaac Sim avec tâches humanoïdes intégrées, Spot SDK de Boston Dynamics (sim-vers-réel propriétaire pour quadrupèdes)
**Maturité :** Stable (★ 1508, 361 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_lab
---
