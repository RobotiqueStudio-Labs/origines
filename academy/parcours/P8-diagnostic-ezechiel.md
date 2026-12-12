# P8 : Diagnostic embarqué du rover (batterie, moteurs, capteurs, communication)

**Collaborateur :** Ezechiel BARA, INSTI de Lokossa (UNSTIM), licence professionnelle en maintenance des systèmes, option maintenance automobile · **Démarrage :** à confirmer · **Mode :** à distance (Lokossa)

## La pièce d'Origines construite

Un module de diagnostic embarqué sous ROS 2 : un noeud qui surveille la batterie, les moteurs, les capteurs et la communication du rover, publie un état de santé lisible et déclenche des alertes avant la panne. C'est la maintenance du rover, faite par le rover lui-même.

## Compétences visées

Maintenance préventive et diagnostic de pannes, noeuds, topics et messages ROS 2 (`diagnostic_msgs`), surveillance de tension, courant et température, détection de capteur muet ou de liaison coupée, journalisation, rapport d'essai.

## Étapes

### Étape 1 : Prise en main
- **Apprendre :** lire `academy/README.md`, `academy/CONTRIBUER.md`, les README de `src/origines_control`, `src/origines_sim` et `src/origines_description`.
- **Livrer :** une page `academy/travaux/ezechiel/questions.md` : ce qui n'est pas clair, et la liste des pannes possibles du rover classées par gravité (analyse type AMDEC).
- [ ] Étape validée

### Étape 2 : Catalogue des mesures et des seuils
- **Apprendre :** `diagnostic_msgs/DiagnosticArray`, niveaux OK, WARN, ERROR, STALE.
- **Livrer :** `docs/diagnostic/mesures.md` : pour chaque organe (batterie, moteurs, capteurs, communication), la grandeur surveillée, la source dans ROS 2, le seuil d'alerte et le seuil d'arrêt, avec la source de chaque valeur.
- **Preuve :** tableau chiffré relu avec Melkior (P2) et William (P3).
- [ ] Étape validée

### Étape 3 : Noeud de diagnostic batterie et moteurs
- **Livrer :** un paquet ROS 2 `origines_diagnostic` avec un noeud qui publie l'état de la batterie et des moteurs sur `/diagnostics`, testé en simulation.
- **Preuve :** enregistrement (rosbag) d'une décharge simulée et d'un moteur bloqué simulé, avec les alertes déclenchées.
- [ ] Étape validée

### Étape 4 : Capteurs et communication
- **Livrer :** détection d'un capteur muet ou incohérent (perception, P1) et d'une perte de liaison, avec un compteur de latence et de messages perdus.
- **Preuve :** scénarios de panne simulés et alertes correspondantes.
- [ ] Étape validée

### Étape 5 : Tableau de bord et essai sur le rover réel
- **Livrer :** affichage de l'état de santé (RViz ou terminal) et rapport d'essai sur le matériel dès son arrivée, avec le gabarit d'essais défini avec Vicentia (P4).
- **Preuve :** rapport d'essai et captures.
- [ ] Étape validée

## Dépendances

P1 (capteurs de perception), P2 (bilan de puissance et batterie), P3 (commande et retour des moteurs), P4 (gabarit d'essais et sécurité).

## Règles de sécurité

Le diagnostic ne coupe jamais seul l'alimentation : il alerte, et toute action de coupure est validée avec Vicentia (P4). Aucun essai sur batterie réelle sans sa check-list. Aucune donnée personnelle dans le dépôt : fichiers lourds (vidéos, rosbag de plus de 20 Mo) sur RSL Cloud.

## Validation du parcours

Étapes 1 à 4 → attestation « Diagnostic embarqué d'un robot mobile sous ROS 2 (conception) ». Étape 5 → mention « essai sur matériel ».
