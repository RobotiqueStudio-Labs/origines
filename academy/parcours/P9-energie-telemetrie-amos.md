# P9 : Énergie et télémétrie du rover

**Collaborateur :** Amos BYLL-CATARIA. **Démarrage :** à confirmer. **Mode :** à distance.

## La pièce d'Origines construite

La connaissance en direct de l'énergie du rover : mesurer la tension, le courant et la consommation, puis envoyer ces valeurs à la station de suivi pour savoir à tout moment combien d'autonomie il reste.

## Compétences visées

Bilan de puissance, mesure de tension et de courant, noeuds, topics et messages ROS 2 (`sensor_msgs/BatteryState`), liaison de télémétrie, journalisation, rapport d'essai.

## Étapes

### Étape 1 : Prise en main
- **Apprendre :** lire `academy/README.md`, `academy/CONTRIBUER.md`, les README de `src/origines_control` et `src/origines_sim`, et les parcours P2 et P8.
- **Livrer :** une page `academy/travaux/amos/questions.md` : ce qui n'est pas clair, et la liste des grandeurs à mesurer et à transmettre.
- [ ] Étape validée

### Étape 2 : Bilan d'énergie et plan de télémétrie
- **Apprendre :** consommation par organe, capacité et décharge d'une batterie.
- **Livrer :** `docs/telemetrie/plan.md` : bilan de consommation du rover, grandeurs transmises, fréquence, format et débit estimé, avec la source de chaque valeur.
- **Preuve :** tableau chiffré relu avec Melkior (P2).
- [ ] Étape validée

### Étape 3 : Noeud d'énergie en simulation
- **Livrer :** un paquet ROS 2 `origines_telemetrie` avec un noeud qui publie l'état de la batterie (tension, courant, charge restante, autonomie estimée), testé en simulation.
- **Preuve :** enregistrement (rosbag) d'une décharge simulée.
- [ ] Étape validée

### Étape 4 : Transmission et suivi
- **Livrer :** envoi des valeurs à la station de suivi, affichage lisible et détection d'une liaison coupée.
- **Preuve :** scénario avec coupure simulée, mesure de la latence et des messages perdus.
- [ ] Étape validée

### Étape 5 : Mesure sur le rover réel (dès l'arrivée du matériel)
- **Livrer :** mesure de la consommation réelle comparée au bilan de l'étape 2, avec le gabarit `docs/essais/GABARIT.md`.
- **Preuve :** courbes et rapport d'essai.
- [ ] Étape validée

## Dépendances

P2 (bilan de puissance et batterie), P3 (consommation des moteurs), P4 (gabarit d'essais et sécurité), P8 (diagnostic : mêmes mesures de batterie, messages à définir ensemble).

## Règles de sécurité

Aucun essai sur batterie réelle sans la check-list de sécurité de Vicentia (P4). Aucune donnée personnelle dans le dépôt : les fichiers de plus de 20 Mo vont sur RSL Cloud.

## Validation du parcours

Étapes 1 à 4 : attestation « Énergie et télémétrie d'un robot mobile (conception) ». Étape 5 : mention « mesure sur matériel ».
