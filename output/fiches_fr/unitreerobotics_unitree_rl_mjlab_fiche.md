---
## unitreerobotics/unitree_rl_mjlab
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 77/100
**Problème résolu :** Fournit un framework d'apprentissage par renforcement léger et modulaire pour l'entraînement de politiques de locomotion et de contrôle moteur sur les robots humanoïdes et quadrupèdes Unitree en utilisant la simulation physique MuJoCo, avec un pipeline de transfert direct sim-vers-réel évitant la dépendance à l'infrastructure Isaac Sim propriétaire.
**Comment ça marche :** Construit sur mjlab (sous-ensemble de l'API MuJoCo + Isaac Lab), intègre RSL-RL 5.4.2 pour l'optimisation de politique, et supporte 8 morphologies de robots Unitree (GO2, A2, AS2, G1, R1, H1_2, H2, H2X). L'entraînement s'exécute en simulation accélérée par GPU (MuJoCo-Warp 3.11) sur Python 3.10–3.13 ; les politiques se déploient sur des robots réels via le SDK Unitree propriétaire. Inclut l'exemple de suivi de mouvement SuperMimic (imitation corps entier H2X à partir de 100 clips de mouvement).
**Spécificité chinoise :** Hébergé par unitreerobotics (Unitree Robotics), un fabricant chinois de robotique humanoïde/quadrupède ; aucune dépendance à HiSilicon, Rockchip, ou autres écosystèmes de puces chinoises—cible l'infrastructure x86/NVIDIA GPU générale. Le projet est le framework de recherche RL propriétaire d'Unitree sans intégration à des normes chinoises plus larges.
**Équivalent occidental :** Isaac Lab (NVIDIA), Dreamer (DeepMind), Legged-RL (CMU)
**Maturité :** Stable (★ 770, 259 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_rl_mjlab
---
