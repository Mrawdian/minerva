---
## unitreerobotics/unitree_sdk2 [MODIFIÉ]
**Type :** Framework
**Domaine :** Robotique
**Score de pertinence :** 66/100
**Problème résolu :** Fournir un SDK C++ unifié pour les robots quadrupèdes et humanoïdes Unitree (Go2, B2, H1, G1) avec communication basée sur DDS, remplaçant le ancien legged_sdk basé sur UDP et permettant la téléopération et le contrôle multiplateformes.
**Comment ça marche :** Le SDK est distribué sous forme de bibliothèques statiques précompilées (x86_64 et aarch64) avec un système de compilation d'exemples basé sur CMake ; il communique via CycloneDDS (version 0.10.2, intégré), dépend de libyaml-cpp, Eigen3 et Boost, et s'exécute sur Ubuntu 20.04 LTS. Le code source n'est pas inclus dans le dépôt ; l'installation copie les en-têtes et les bibliothèques vers un préfixe système ou un répertoire spécifié par l'utilisateur. Les exemples démontrent les requêtes d'état du robot, les commandes de mouvement et l'accès aux capteurs via DDS.
**Spécificité chinoise :** Unitree Robotics (Hangzhou) fabrique des robots quadrupèdes (Go2, B2, A1, Go1, B1) et des humanoïdes (H1, G1) pour lesquels ce SDK est l'interface de contrôle principale. L'entreprise produit également des actionneurs propriétaires et des LiDARs intégrés à ces plates-formes.
**Équivalent occidental :** Spot SDK (Boston Dynamics)
**Maturité :** Stable (★ 1511, 409 forks, mis à jour 2026-12)
**Langue :** Anglais
**GitHub :** https://github.com/unitreerobotics/unitree_sdk2
---
