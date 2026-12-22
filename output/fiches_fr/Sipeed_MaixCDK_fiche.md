---
## Sipeed/MaixCDK
**Type :** Framework
**Domaine :** Embarqué
**Score de pertinence :** 45/100
**Problème résolu :** Fournir un SDK unifié C/C++ pour l'inférence IA en périphérie, la vision par machine et l'IoT sur les cartes Sipeed Maix-series et Linux, en abstrayant les interfaces périphériques spécifiques au matériel (caméra, affichage, accélérateurs) et en proposant des enveloppes pré-construites pour les algorithmes courants (détection d'objets, segmentation, reconnaissance QR/AprilTag).
**Comment ça marche :** MaixCDK est une bibliothèque C/C++ se superposant au matériel Sipeed Maix (MaixCAM, MaixCAM-Pro) et à Linux générique, exposant des API pour l'exécution de modèles IA (inférence accélérée par matériel), des pipelines de vision basés sur OpenCV, et les périphériques UART/I2C/SPI/GPIO/PWM/ADC. Les dépendances principales incluent OpenCV ; les modèles sont exécutés via des accélérateurs spécifiques à la plateforme. Des liaisons Python parallèles (MaixPy) maintiennent la parité des API. Le système de construction est basé sur CMake avec compilation en une seule commande et support de débogage en ligne.
**Spécificité chinoise :** Sipeed est un fournisseur chinois de systèmes embarqués spécialisé dans les cartes RISC-V et accélérateurs IA ; MaixCDK cible la gamme MaixCAM propriétaire de Sipeed, qui intègre le SoC Kendryte K230 (une puce RISC-V conçue par Sipeed/Canaan avec capacités de traitement neuronal) et autres matériel Sipeed. L'écosystème est étroitement couplé à la plateforme commerciale de Sipeed (IDE MaixVision, app store MaixHub).
**Équivalent occidental :** OpenCV (bibliothèque de vision par ordinateur), TensorFlow Lite (inférence), Pico SDK (embarqué cross-platform bare-metal C), NVIDIA Jetson Linux SDK (IA en périphérie + vision sur SoM)
**Maturité :** Actif (★ 1, mis à jour 2026-12)
**Langue :** Bilingue CN-EN
**Gitee :** https://gitee.com/Sipeed/MaixCDK
---
