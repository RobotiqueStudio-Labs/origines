# Étape 1 : Questions (P9, Énergie et télémétrie)

Amos BYLL-CATARIA

## Ce qui n'est pas clair

1. Ma fiche PDF reçue sur WhatsApp (`Fiche_tache_P9_Amos`) et la fiche P9 de la PR #9 ne donnent pas les mêmes étapes (cahier des mesures + firmware ESP32 dans le PDF, plan de télémétrie + simulation ROS 2 dans la PR #9). Laquelle je suis pour l'étape 2 du 26 décembre ?
2. Le bilan de puissance de P2 (`hardware/puissance/bilan.md`) n'est pas encore sur le dépôt. Quelle batterie est prévue (chimie, tension, capacité) et quel est le courant max des moteurs ?
3. Est-ce que le capteur de courant (INA226 ou shunt) et la sonde de température sont déjà dans la commande matériel de fin décembre ? Et est-ce que Melkior (P2) les met sur son PCB ou en module externe ?
4. Qui lit les capteurs sur le rover : l'ESP32 de William (P3), un autre ESP32, ou le Raspberry Pi 5 directement ?
5. Avec Ezechiel (P8), est-ce qu'on part bien sur un topic `/battery_state` que je publie et qu'il lit pour `/diagnostics` ? Et comment je me répartis les mesures sur banc avec Aretha (P5) ?
6. Les README de `src/origines_control` et `src/origines_sim` ne sont pas sur `main`. Aussi, le README principal indique Ubuntu 26.04 et ROS 2 Lyrical Luth : on travaille bien sur cette version ?

## Risques que je vois déjà

- Si le capteur de courant n'est pas dans la commande de fin décembre, on n'aura que la tension, donc une autonomie mal estimée.
- Les pics de courant au démarrage des moteurs peuvent faire chuter le 5 V et redémarrer le Raspberry Pi 5.
- Quand l'arrêt d'urgence (P4) coupe les moteurs, il faut que la télémétrie batterie reste alimentée pour continuer à remonter l'état.

## Grandeurs à mesurer (première liste)

- Tension batterie (V) et courant total (A) à l'entrée de la carte de puissance
- Courant des moteurs (A)
- Température batterie (°C)
- Tension du rail 5 V du Raspberry Pi 5 (V)
- Tension par cellule (V), si on part sur une LiPo
- Charge restante (%), énergie consommée (Wh) et autonomie estimée (min)
