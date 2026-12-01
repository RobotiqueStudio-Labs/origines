# P4 · Sécurité et essais

**Collaboratrice :** Vicentia BONOU · **Base :** tâche T-003 · **Attente exprimée :** monter en électronique appliquée et apprendre à documenter des essais

## La pièce d'Origines construite

Deux choses dont toute l'équipe dépend : l'**arrêt d'urgence** qui coupe les moteurs quoi qu'il arrive dans le logiciel, et la **méthode d'essais** qui permet de dire honnêtement « ça marche » ou « ça ne marche pas ». L'arène d'essais complète le tout.

## Compétences visées

Conception d'une chaîne de sécurité matérielle, relais et contacts, prototypage Arduino, rédaction de protocoles et de rapports d'essais.

## Étapes

### Étape 1 · Le gabarit de rapport d'essais
- **Livrer :** `docs/essais/GABARIT.md` : objectif, configuration (versions, matériel), protocole, critères de réussite, résultats chiffrés, anomalies, conclusion.
- **Preuve :** utilisé par Samir (P1) pour son premier rapport en simulation.
- [ ] Étape validée

### Étape 2 · Principe de l'arrêt d'urgence
- **Apprendre :** coupure de puissance par contact normalement fermé, différence entre arrêt logiciel et arrêt matériel.
- **Livrer :** `hardware/arret-urgence/principe.md` : bouton coup-de-poing qui coupe l'alimentation des drivers moteurs + signal lu par le Raspberry Pi ; à valider avec Melkior (P2).
- [ ] Étape validée

### Étape 3 · Prototype sur table
- **Livrer :** montage avec le kit Arduino/ESP32 partagé : un moteur tourne, appui sur le bouton → moteur coupé en moins de 100 ms, signal remonté au microcontrôleur.
- **Preuve :** vidéo + mesure au multimètre, rapport rédigé avec le gabarit de l'étape 1.
- [ ] Étape validée

### Étape 4 · L'arène
- **Livrer :** `docs/arene.md` : dimensions alignées sur l'arène de simulation (4 × 4 m), sol, marquages au sol des points de départ et d'arrivée, éclairage, objets de test (cube rouge de 10 cm, cube bleu, caisse obstacle), règles de sécurité.
- [ ] Étape validée

### Étape 5 · Responsable des essais réels
- **Livrer :** check-list avant chaque essai sur le rover réel, et tenue du registre des essais de janvier-mars 2027.
- [ ] Étape validée

## Dépendances

P2 (intégration de l'arrêt d'urgence sur la carte), P1 et P3 (premiers utilisateurs du gabarit et de l'arène).

## Validation du parcours

Étapes 1 à 4 → attestation « Sécurité matérielle et méthodologie d'essais ». Étape 5 → mention « responsable d'essais sur robot réel ».
