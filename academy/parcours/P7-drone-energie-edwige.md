# P7 · Énergie et propulsion électrique du drone éclaireur

**Collaboratrice :** Edwige SODEGBE · **Démarrage :** 9 décembre 2026 · **Mode :** à distance (Lokossa)

## La pièce d'Origines construite

La chaîne d'énergie du drone éclaireur : batterie, distribution, moteurs et variateurs, avec un bilan de masse et de puissance qui dit honnêtement combien de temps il vole. C'est l'équivalent, côté drone, de ce que P2 fait pour le rover.

## Compétences visées

Bilan de masse et de puissance, choix moteurs / variateurs (ESC) / hélices / batterie LiPo, schéma de distribution d'énergie, bonnes pratiques de sécurité batterie, mesure et rapport d'essai.

## Étapes

### Étape 1 · Prise en main
- **Apprendre :** lire `academy/README.md`, `academy/CONTRIBUER.md`, `src/origines_drone/README.md` et le bilan de puissance du rover (P2).
- **Livrer :** une page `academy/travaux/edwige/questions.md` : ce qui n'est pas clair ou paraît risqué dans le drone tel qu'il est décrit.
- [ ] Étape validée

### Étape 2 · Bilan de masse et de puissance
- **Apprendre :** relation poussée / masse, courant en vol stationnaire, capacité et décharge d'une batterie LiPo.
- **Livrer :** `hardware/drone-puissance/bilan.md` : masse de chaque élément, poussée nécessaire, courant en vol stationnaire et en pointe, autonomie estimée.
- **Preuve :** tableau chiffré, sources des valeurs citées.
- [ ] Étape validée

### Étape 3 · Choix de la chaîne propulsive
- **Livrer :** moteurs, variateurs, hélices et batterie retenus, avec une liste de composants (BOM) disponibles au Bénin ou commandables.
- **Preuve :** liste validée en point hebdo **avant le passage des commandes (semaine 4 de décembre)**.
- [ ] Étape validée

### Étape 4 · Distribution d'énergie et sécurité
- **Livrer :** `hardware/drone-puissance/schema.md` : schéma bloc (batterie, protection, distribution, alimentation du calculateur de vol, mesure de tension et de courant) et plan de câblage, avec la check-list de sécurité batterie à définir avec Vicentia (P4).
- [ ] Étape validée

### Étape 5 · Mesure sur banc (dès l'arrivée du matériel)
- **Livrer :** mesure de la poussée et du courant d'un moteur avec son variateur et son hélice, comparée au bilan de l'étape 2, avec le gabarit `docs/essais/GABARIT.md`.
- **Preuve :** courbes et rapport d'essai.
- [ ] Étape validée

## Dépendances

P2 (méthode du bilan de puissance), P4 (gabarit d'essais, sécurité batterie), P6 (cotes et masses du drone modélisé).

## Validation du parcours

Étapes 1 à 4 → attestation « Énergie et propulsion électrique d'un drone (conception) ». Étape 5 → mention « mesure sur banc ».
