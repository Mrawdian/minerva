---
## unitreerobotics/R1-7A
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 61/100
**Problème résolu :** Fournit un cadre de téléopération pour les bras monoaxe et biaxe Unitree R1-7A équipés de préhenseurs Dex1, commandés via des contrôleurs VR PICO, avec enregistrement multi-caméra synchronisé et relecture de trajectoire en simulation ou sur matériel réel.
**Comment ça marche :** Système de téléopération basé sur Python utilisant l'entrée du contrôleur PICO pour suivre la pose de l'effecteur terminal du bras, commandant sept articulations et le préhenseur via communication série 485 (boucle de contrôle 90 Hz, observation caméra 30 Hz). Collecte les flux multi-caméra et la télémétrie articulaire au format MCAP pour relecture hors ligne ; prend en charge la simulation basée sur MuJoCo pour la vérification de trajectoire sans matériel réel. Les dépendances incluent les SDK du bras/préhenseur d'Unitree, XRoboToolkit (bibliothèque client PICO), Placo (cinématique) et MuJoCo ; s'exécute sur Linux x86 avec environnement Python conda.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) a développé le bras sept axes R1-7A et les effecteurs terminaux de préhenseur Dex1 ; ce cadre cible directement ces actionneurs propriétaires et leur protocole de contrôle basé sur série 485. Le référentiel exploite la simulation MuJoCo et l'intégration XRoboToolkit pour la couche d'interface VR.
**Équivalent occidental :** Mobile ALOHA (Stanford) — SDK de téléopération pour bras doubles avec enregistrement et relecture multi-caméra, Stretch Body (Hello Robot) — cadre de téléopération pour bras modulaires, Isaac Manipulator (NVIDIA) — SDK de contrôle de bras basé sur simulation
**Maturité :** Actif (★ 13, mis à jour 2026-11)
**Langue :** Bilingue CN-EN
**GitHub :** https://github.com/unitreerobotics/R1-7A
---
