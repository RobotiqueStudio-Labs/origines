# P5 · Intégration électrique du rover

**Collaboratrice :** Aretha FAGLA · **Démarrage :** 21 décembre 2026 (après sa soutenance) · **Créneaux :** jeudi et samedi · **Mode :** à distance et sur place

## La pièce d'Origines construite

Le rover physique, branché et mesuré : faisceau de câbles, banc de test des moteurs, mesures de courant et de tension. C'est le passage du schéma au robot qui roule, au moment où le matériel commandé arrive.

## Compétences visées

Plan de câblage, banc de mesure, instrumentation (courant, tension, température), assemblage électrique d'un robot mobile, rapports d'essais.

## Étapes

### Étape 1 · Prise en main (semaine du 21 déc.)
- **Apprendre :** lire `academy/README.md`, le bilan de puissance et le schéma de P2, la liste du matériel commandé.
- **Livrer :** une page `academy/travaux/aretha/questions.md` : ce qui manque ou paraît risqué dans le schéma.
- [ ] Étape validée

### Étape 2 · Plan de câblage
- **Livrer :** `hardware/cablage/plan.md` : chaque liaison (de, vers, section de fil, connecteur, couleur), repérage des câbles, ordre de montage.
- [ ] Étape validée

### Étape 3 · Banc de test moteurs
- **Livrer :** banc ESP32 + capteur de courant (INA219 ou équivalent) : courant à vide, en charge et au démarrage pour chaque moteur, avec le firmware de William (P3).
- **Preuve :** courbes et rapport d'essai (gabarit de P4).
- [ ] Étape validée

### Étape 4 · Assemblage électrique du prototype (janv.-févr. 2027)
- **Livrer :** rover câblé selon le plan, première mise sous tension suivant la check-list de P4, mesures aux points clés.
- **Preuve :** photos du câblage, rapport de mise sous tension.
- [ ] Étape validée

### Étape 5 · Autonomie réelle
- **Livrer :** mesure de l'autonomie batterie du rover en roulage, comparée au bilan de P2.
- [ ] Étape validée

## Option : télémétrie

Étude d'une liaison LoRa entre le rover et une base, en préparation de la version 3 (télémétrie et collecte de données, été 2027), en s'appuyant sur son expérience de communication hybride.

## Dépendances

P2 (schéma et carte), P3 (firmware moteurs), P4 (check-list et arrêt d'urgence).

## Validation du parcours

Étapes 1 à 3 → attestation « Instrumentation et banc de test ». Étapes 4 et 5 → mention « intégration sur robot réel ».
