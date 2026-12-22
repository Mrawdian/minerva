---
## Sipeed/MaixPy
**Type :** Framework
**Domaine :** Edge AI
**Score de pertinence :** 47/100
**Problème résolu :** Fournir des liaisons Python et un environnement de développement intégré pour le développement rapide d'applications de vision par IA et audio sur du matériel embarqué compact (cartes MaixCAM) sans nécessiter une expertise approfondie en C/C++ ou systèmes embarqués ; inclut la formation en ligne et le pipeline de déploiement de modèles.
**Comment ça marche :** MaixPy v4 est un framework Python superposé sur des abstractions matérielles pour Sophgo SG2002 (MaixCAM) et le Kendryte K210 hérité. Il expose la capture caméra, la sortie affichage, l'inférence de réseau de neurones (via nn.Classifier et autres opérateurs), les périphériques UART/I2C/SPI et le traitement audio par le biais d'API Python haut niveau. L'exécution est associée à MaixVision (une station de travail de développement) et MaixHub (service cloud de formation et d'optimisation de modèles). L'inférence sous-jacente utilise probablement un moteur personnalisé ou fourni par Sophgo ; le fichier README fait référence au format de modèle .mud et à la compatibilité MobileNetV2.
**Spécificité chinoise :** Sipeed (矽速科技, Shenzhen) fabrique la famille de matériel MaixCAM construite sur le SoC Sophgo SG2002 ; MaixPy cible exclusivement cette carte et s'intègre à la plateforme cloud MaixHub de Sipeed pour les flux de travail de déploiement sur appareil.
**Équivalent occidental :** MicroPython (Damien George), CircuitPython (Adafruit), OpenMV IDE (OpenMV)
**Maturité :** Actif (★ 2 sur Gitee, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixPy
---
