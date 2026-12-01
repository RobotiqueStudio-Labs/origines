# P2 · Électronique de puissance du rover

**Collaborateur :** Melkior FOLLY · **Mode :** à distance (Lokossa), sessions sur place ponctuelles

## La pièce d'Origines construite

La carte qui alimente et relie tout le rover : batterie → protection → régulation 5 V pour le Raspberry Pi 5 → drivers moteurs → entrée d'arrêt d'urgence. C'est elle qui transforme un tas de modules en robot fiable.

## Compétences visées

Bilan de puissance, choix de composants, schéma et routage KiCad, règles ERC/DRC, fichiers de fabrication, revue de conception.

## Étapes

### Étape 1 · Bilan de puissance
- **Apprendre :** fiches techniques du Raspberry Pi 5 ([documentation officielle](https://www.raspberrypi.com/documentation/)), des moteurs et du LiDAR retenus.
- **Livrer :** `hardware/puissance/bilan.md` : consommation de chaque élément (nominal et pointe), choix de la batterie, autonomie estimée.
- **Preuve :** tableau chiffré, sources des valeurs citées.
- [ ] Étape validée

### Étape 2 · Architecture et composants
- **Livrer :** schéma bloc (batterie, fusible, interrupteur, arrêt d'urgence, régulateur 5 V / 5 A, drivers moteurs, connecteurs) et première liste de composants disponibles au Bénin ou commandables.
- **Preuve :** schéma bloc validé en point hebdo **avant la semaine 3 de décembre (gel du matériel)**.
- [ ] Étape validée

### Étape 3 · Schéma KiCad
- **Apprendre :** [documentation KiCad](https://docs.kicad.org)
- **Livrer :** projet KiCad dans `hardware/puissance/`, ERC sans erreur, entrée d'arrêt d'urgence définie avec Vicentia (P4).
- [ ] Étape validée

### Étape 4 · Routage
- **Livrer :** PCB routé (largeurs de pistes dimensionnées pour le courant moteurs), DRC sans erreur, vue 3D exportée en STEP pour Kemerdy (P6).
- [ ] Étape validée

### Étape 5 · Fabrication et revue
- **Livrer :** Gerber, BOM finale, note de revue (choix, risques, tests à faire à la mise sous tension).
- **Preuve :** la BOM sert au passage des commandes (semaine 4 de décembre ou janvier pour la carte).
- [ ] Étape validée

## Option

Supports mécaniques en CAO 3D pour la carte et la batterie, si le temps le permet.

## Dépendances

P4 (arrêt d'urgence), P5 (Aretha, câblage et mesures sur la carte), P3 (William, besoins des drivers moteurs).

## Validation du parcours

Étapes 1 à 5 fusionnées → attestation de compétence « Conception de carte électronique (KiCad) ». Carte fabriquée et testée → mention « validé sur matériel ».
