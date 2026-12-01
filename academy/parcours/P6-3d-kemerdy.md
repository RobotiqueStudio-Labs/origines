# P6 · Modèles 3D et rendu

**Collaborateur :** Kemerdy AYIVI · **Démarrage :** 1er décembre 2026 · **Indisponible :** janvier 2027 (examens) · **Créneaux :** mardi à dimanche

## La pièce d'Origines construite

L'image d'Origines : le rover et le drone modélisés en 3D, utilisés dans la simulation Gazebo, dans le simulateur web ORIGINES Live et dans la vidéo de présentation de la Mission 001. Ce que le public verra en premier.

## Compétences visées

Modélisation Blender à partir de cotes réelles, export glTF et maillages pour la robotique, intégration dans un URDF, rendu et animation.

> L'essentiel du parcours (étapes 1 à 4) tient en décembre, avant la période d'examens.

## Étapes

### Étape 1 · Le rover en 3D
- **Apprendre :** [manuel Blender](https://docs.blender.org/manual/en/latest/) (modélisation à l'échelle, unités en mètres), dimensions du rover dans `origines_description/urdf/origines_rover.urdf`.
- **Livrer :** `hardware/3d/rover.blend`, à l'échelle réelle, pièces séparées (châssis, roues, LiDAR, caméra).
- **Preuve :** rendu de face, de profil et de trois quarts.
- [ ] Étape validée

### Étape 2 · Le rover dans la simulation
- **Livrer :** export en maillage (`.dae` ou `.glb`) et remplacement des formes simples de l'URDF par ce maillage (partie visuelle seulement, collisions inchangées).
- **Preuve :** capture RViz et Gazebo du nouveau rover.
- [ ] Étape validée

### Étape 3 · Le drone éclaireur
- **Livrer :** `hardware/3d/drone.blend`, quadrirotor de classe X500 (le modèle utilisé dans la simulation PX4), hélices animables, export glTF pour ORIGINES Live.
- [ ] Étape validée

### Étape 4 · Rendu pour la vidéo Mission 001
- **Livrer :** une séquence animée de 10 à 20 secondes : le drone survole l'arène et repère la caisse, le rover change de chemin.
- **Preuve :** rendu vidéo dans le dossier partagé RSL, lien dans la PR ; utilisé dans un Log.
- [ ] Étape validée

### Étape 5 · Après les examens (février 2027)
- **Livrer, au choix :** modèle 3D du rover réel tel que construit (photos du prototype), ou prototype interactif sous Godot pour piloter le rover avec son propre code.
- [ ] Étape validée

## Dépendances

P2 (Melkior, vue 3D de la carte en STEP), P1 (Samir, position de la caméra).

## Validation du parcours

Étapes 1 à 4 → attestation « Modélisation 3D pour la robotique ».
