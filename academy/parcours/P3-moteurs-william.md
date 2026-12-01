# P3 · Commande des moteurs

**Collaborateur :** William AKLAMAVO · **Base :** tâche T-002 · **Attente exprimée :** passer du logiciel au robot réel

## La pièce d'Origines construite

Le lien entre le cerveau et les roues : une commande ROS 2 `/cmd_vel` devient une vitesse réelle sur chaque moteur, et les encodeurs renvoient l'odométrie. Sans cette pièce, la navigation de la simulation reste dans l'ordinateur.

## Compétences visées

Cinématique d'un robot différentiel, firmware ESP32, liaison série ou micro-ROS, nœud ROS 2, odométrie, tests unitaires, mise en service sur Raspberry Pi 5.

## Étapes

### Étape 1 · Cinématique, en logiciel pur
- **Apprendre :** modèle du robot différentiel (vitesses linéaire et angulaire → vitesses de roues), paramètres du rover dans l'URDF.
- **Livrer :** module Python `diff_drive.py` + tests unitaires (`pytest`) dans `src/origines_control/`.
- **Preuve :** tests verts.
- [ ] Étape validée

### Étape 2 · Firmware ESP32
- **Apprendre :** [Arduino-ESP32](https://docs.espressif.com/projects/arduino-esp32/en/latest/) (PWM/LEDC, interruptions pour encodeurs)
- **Livrer :** `firmware/esp32_moteurs/` : reçoit des consignes de vitesse par série, pilote deux moteurs du kit, renvoie les tops encodeurs, s'arrête si plus de consigne depuis 300 ms.
- **Preuve :** vidéo courte sur banc avec les moteurs du kit.
- [ ] Étape validée

### Étape 3 · Pont ROS 2
- **Apprendre :** [micro-ROS](https://micro.ros.org) ou liaison série simple : choisir et justifier en une page.
- **Livrer :** nœud `motor_bridge` : `/cmd_vel` → ESP32, encodeurs → `/odom` et TF.
- **Preuve :** `ros2 topic echo /odom` cohérent quand on tourne les roues à la main.
- [ ] Étape validée

### Étape 4 · Raspberry Pi 5
- **Livrer :** procédure d'installation (OS, ROS 2, dépôt Origines) dans `docs/installation_pi5.md`, testée de bout en bout ; mesure de charge CPU avec la perception de P1.
- [ ] Étape validée

### Étape 5 · Mise en service sur le rover
- **Livrer :** réglage des gains, rover qui suit une consigne de 1 m en ligne droite et un quart de tour, rapport d'essai.
- **Preuve :** écart mesuré et vidéo.
- [ ] Étape validée

## Dépendances

P2 (Melkior, drivers et alimentation), P4 (Vicentia, arrêt d'urgence), P1 (Samir, consommateur de `/cmd_vel`).

## Validation du parcours

Étapes 1 à 3 → attestation « Interface ROS 2 / embarqué ». Étapes 4 et 5 → mention « validé sur robot réel ».
