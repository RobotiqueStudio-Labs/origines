# Étape 2 : Cahier des mesures (P9, Énergie et télémétrie)

Amos BYLL-CATARIA

Ce cahier suit la fiche PDF `Fiche_tache_P9_Amos`. Le bilan de Melkior (P2), `hardware/puissance/bilan.md` sur la branche `academy/melkior/e1-bilan-puissance`, ne chiffre encore que le Raspberry Pi 5 et l'ESP32. La batterie, les moteurs et le LiDAR sont encore à « ? ». Les plages de courant restent donc provisoires.

## Grandeurs

- Tension batterie (V), à l'entrée de la carte de puissance
- Courant total (A), au même endroit
- Courant des moteurs (A)
- Température de la batterie (°C)

Je garde aussi la tension du rail 5 V du Raspberry Pi 5, déjà notée à l'étape 1. D'après le bilan P2, ce rail est en 5 V, avec 2 A en nominal et 5 A en pointe pour le Raspberry Pi 5, et 0,10 A en nominal et 0,5 A en pointe pour l'ESP32. Ces courants sont ceux du rail 5 V, pas ceux de la batterie.

## Tableau

| Grandeur | Plage provisoire | Précision visée | Emplacement | Composant proposé |
|---|---|---|---|---|
| Tension batterie | Non fixée par P2. Hypothèse de travail, non confirmée : LiPo 3S (12,6 V à pleine charge) ou 4S (16,8 V à pleine charge). | Pas de 4 mV, erreur max. 0,5 % avec l'INA219. Pas de 1,25 mV, erreur de gain max. 0,1 % avec l'INA226. | Entrée batterie de la carte de puissance P2 | INA226 (sur commande). À défaut, module INA219, disponible localement au Bénin (notamment chez GHT) ou sur commande. |
| Courant total | Non fixée. Les courants moteurs et LiDAR ne sont pas dans le bilan P2. | Dépend du shunt. Un module INA219 standard avec shunt de 0,1 Ω couvre jusqu'à ±3,2 A avec une résolution de 0,8 mA. | Même entrée, shunt en série sur le plus batterie | Même capteur que la tension batterie |
| Courant des moteurs | Non fixée. Ligne « Moteur (x2) » encore à « ? » dans le bilan P2. | Même principe, shunt à dimensionner quand le courant de pointe sera connu. | Alimentation des drivers moteurs, sur la carte P2. Aucun branchement sur le circuit des moteurs sans validation de RSL. | Second capteur de courant, même famille (INA226 ou INA219 avec shunt adapté) |
| Température batterie | -10 °C à +85 °C pour la précision annoncée de la sonde (plage totale -55 °C à +125 °C). | ±0,5 °C de -10 °C à +85 °C | Sonde plaquée contre la batterie | Sonde DS18B20 étanche, disponible localement au Bénin (notamment chez GHT) ou sur commande |
| Tension du rail 5 V | Autour de 5 V. Le bilan P2 indique 5 V pour le Raspberry Pi 5 et l'ESP32. | Même capteur de tension que ci-dessus, si on en met un sur ce rail | Sortie du régulateur 5 V de la carte P2 | INA219 ou INA226, mesure de tension bus |

## Ce qui reste provisoire

- P2 n'a pas encore choisi la chimie, la tension ni la capacité de la batterie. L'hypothèse LiPo 3S ou 4S sert seulement à vérifier que la tension reste sous 26 V (INA219) et sous 36 V (INA226).
- Le courant de pointe des moteurs et du LiDAR n'est pas connu. On ne peut pas encore fixer le shunt, ni dire si un module INA219 limité à 3,2 A suffit.
- La question de l'étape 1 reste ouverte : capteur sur le PCB de Melkior, ou module externe.
- Les prix et stocks exacts au Bénin seront confirmés auprès de GHT une fois les références et les shunts figés.

## Interfaces

- William (P3) : on ne sait pas encore qui lit les capteurs, son ESP32, un autre ESP32, ou le Raspberry Pi 5.
- Ezechiel (P8) : le nom du topic et le format du message restent à convenir. À l'étape 1, j'ai proposé `/battery_state`.

## Sources

- Fiche de tâche P9, étape 2 : grandeurs, plages, précision visée, emplacement des capteurs, composants disponibles au Bénin ou commandables.
- Bilan P2, branche `academy/melkior/e1-bilan-puissance` : https://github.com/RobotiqueStudio-Labs/origines/blob/academy/melkior/e1-bilan-puissance/hardware/puissance/bilan.md
- Fiche technique TI INA219 : https://www.ti.com/lit/ds/symlink/ina219.pdf
- Fiche technique TI INA226 : https://www.ti.com/lit/ds/symlink/ina226.pdf
- Approvisionnement local au Bénin : Houeto Technologies & Services (GHT), disponibilité et tarifs à confirmer après choix définitif des shunts.
