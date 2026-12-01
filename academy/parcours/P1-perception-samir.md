# P1 · Perception du rover

**Collaborateur :** Samir DEGUENON · **Créneaux :** samedi et dimanche · **Base :** son plan T-001 (nov. 2026)

## La pièce d'Origines construite

Le rover reçoit la consigne « va vers l'objet rouge », le trouve à la caméra, s'en approche et s'arrête à 0,5 m (± 0,15 m), sans toucher d'obstacle. C'est la première capacité de perception guidée du rover, et la base du futur « le rover voit ce que le drone lui signale ».

## Compétences visées

OpenCV (HSV, morphologie, contours), nœuds ROS 2 en Python, machine à états, fusion simple caméra + LiDAR, mesure de latence, protocole d'essais.

## Étapes

### Étape 1 · Caméra dans la simulation
- **Apprendre :** [Tutoriels ROS 2](https://docs.ros.org/en/rolling/Tutorials.html) (topics, nœuds Python) · [Capteurs Gazebo](https://gazebosim.org/docs)
- **S'exercer :** lancer `origines_sim`, lister les topics, publier sur `/cmd_vel`.
- **Livrer :** ajouter une caméra au rover dans `origines_description/urdf/origines_rover.urdf` (pont `ros_gz` vers `/camera/image_raw`) et un cube rouge de 10 cm dans `arena.sdf`.
- **Preuve :** capture de l'image caméra dans RViz.
- [ ] Étape validée

### Étape 2 · Détection HSV
- **Apprendre :** [OpenCV, espaces de couleur et suivi d'objet](https://docs.opencv.org/4.x/df/d9d/tutorial_py_colorspaces.html)
- **S'exercer :** script hors ROS sur des images enregistrées : masque rouge en double plage, morphologie, plus grand contour.
- **Livrer :** nœud `origines_perception` qui publie `/target_status` et `/target_debug_image`.
- **Preuve :** image de debug avec la boîte englobante, cube bleu à côté non détecté (test T4).
- [ ] Étape validée

### Étape 3 · Machine à états et approche
- **Livrer :** états ATTENTE → RECHERCHE → APPROCHE → ARRIVÉ / INTROUVABLE / OBSTACLE, contrôle proportionnel sur l'écart horizontal, `/target_command` en entrée, `/cmd_vel` en sortie.
- **Preuve :** vidéo de la simulation, de la consigne à l'arrêt.
- [ ] Étape validée

### Étape 4 · Sécurité LiDAR
- **Livrer :** masquage d'un secteur de ± α autour de l'azimut de la cible ; arrêt si obstacle à moins de 0,3 m hors secteur.
- **Preuve :** test T6 (obstacle sur le trajet) réussi en simulation.
- [ ] Étape validée

### Étape 5 · Mesures et rapport
- **Livrer :** essais T1 à T8 en simulation, latence image → `/cmd_vel` mesurée, rapport dans `docs/essais/` (gabarit de Vicentia, P4).
- **Preuve :** tableau des critères d'acceptation du plan T-001, rempli.
- [ ] Étape validée

### Étape 6 · Passage au réel (après livraison du matériel)
- **Livrer :** rejeu sur vidéos réelles, montage de la caméra, essais sur le rover réel avec l'arrêt d'urgence de P4.
- **Preuve :** vidéo de démo de 1 à 2 minutes, utilisée pour un Log.
- [ ] Étape validée

## Dépendances

P3 (William) pour le pont moteurs et le Raspberry Pi 5, P4 (Vicentia) pour l'arrêt d'urgence et l'arène, P6 (Kemerdy) si le modèle 3D du rover change.

## Validation du parcours

Étapes 1 à 5 fusionnées → attestation de compétence « Perception robotique ROS 2 / OpenCV ». Étape 6 → mention « validé sur robot réel ».
