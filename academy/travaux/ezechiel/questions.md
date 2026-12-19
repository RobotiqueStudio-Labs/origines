# Étape 1 — Prise en main du projet ORIGINES

**Auteur :** Ezechiel BARA  
**Parcours :** P8 — Diagnostic embarqué du rover  
**Branche :** `academy/ezechiel/etape-1`  
**Date :** 2026-12  
**Statut :** en cours — en attente de validation RSL

---

## Ce que j'ai compris du rover

Après lecture des fichiers du dépôt, voici ma compréhension du système.

Le rover ORIGINES utilise une architecture différentielle avec deux roues avant motrices et deux roues arrière libres. Sa structure mécanique est représentée dans `origines_rover.urdf` : châssis de 25 × 15 × 6 cm, 2 kg, quatre roues (rayon 32,5 mm), un LiDAR 360° à 10 Hz monté sur le dessus. La simulation tourne sous Gazebo avec ROS 2 ; le nœud `avoidance_node.py` pilote le rover en lisant `/scan` et en publiant sur `/cmd_vel`. Nav2 et SLAM sont configurés dans des fichiers de lancement séparés (`nav.launch.py`, `slam.launch.py`) et ne démarrent pas avec la simulation par défaut.

La réalisation du rover physique n'est pas encore confirmée dans les documents consultés. Les composants matériels — Raspberry Pi 5, ESP32, batterie LiPo, drivers moteurs, capteur de courant — sont mentionnés dans les fiches P2 à P5, mais sans spécifications confirmées dans le code.

Pour mon parcours P8, je dois créer un nœud ROS 2 qui surveille la santé du rover (batterie, moteurs, capteurs, communication) et publie des alertes. En simulation, les topics `/scan`, `/odom`, `/cmd_vel` et `/joint_states` sont déjà disponibles. Les données de tension et de courant ne sont pas encore disponibles dans les topics identifiés en simulation. Leur intégration dépendra des capteurs et du travail de P2, P3 et P5.

> **Règle de sécurité P8 :** le module de diagnostic publie des alertes uniquement. Toute action de coupure relève du dispositif d'arrêt d'urgence prévu dans le parcours P4.

---

## Questions à poser à l'équipe RSL

**Batterie et alimentation** *(bloquant pour l'Étape 2)*

1. Quelle batterie LiPo est retenue ? Capacité, tension nominale, nombre de cellules ?
2. Y a-t-il un BMS intégré ? Quelles sont ses protections (sous-tension, surintensité, température) ?
3. Quels seuils sont prévus par cellule : tension d'alerte et tension de coupure ?
4. La tension et le courant seront-ils publiés sur un topic ROS 2 ? Qui s'en occupe — P2 ou P5 ?
5. Le courant de chaque moteur sera-t-il mesurable individuellement ?

**Moteurs et communication interne**

6. Quelle liaison est retenue entre le Raspberry Pi et l'ESP32 : UART série, micro-ROS, autre ?
7. Le watchdog ESP32 à 300 ms est-il confirmé ? Prévoit-on un signal de retour (heartbeat) vers le Raspberry Pi ?
8. L'arrêt d'urgence remonte-t-il un signal au Raspberry Pi ? Sur quel GPIO ou topic ?

**Capteurs et périmètre P8**

9. Quel LiDAR physique est retenu ? Son topic ROS 2 sera-t-il `/scan` comme en simulation ?
10. Y a-t-il un IMU prévu sur le rover physique ?
11. La caméra de Samir (P1) doit-elle être intégrée dans le périmètre de surveillance du P8 ?

**Architecture du module diagnostic**

12. `origines_diagnostic` doit-il être un paquet ROS 2 indépendant ou s'intégrer dans un paquet existant ?
13. L'interface de publication est-elle `diagnostic_msgs/DiagnosticArray` sur `/diagnostics`, ou reste-t-elle à définir ?
14. Quel outil est prévu pour afficher l'état de santé : RViz, `rqt_robot_monitor`, terminal ?

---

## AMDEC simplifiée — pannes possibles du rover

**Niveaux :** G1 faible · G2 modérée · G3 sérieuse · G4 critique

> Les effets décrits sont des effets potentiels. Leur réalisation dépend des protections en place. Les niveaux seront précisés à l'Étape 2.

| Composant | Mode de défaillance | Effet potentiel | G |
|---|---|---|---|
| Batterie LiPo | Tension sous le seuil bas | Arrêt brutal ou comportement imprévisible — gravité conditionnelle à la présence et au dimensionnement d'un BMS | G3–G4 |
| Batterie LiPo | Surconsommation en pointe | Échauffement possible de la batterie et des composants — risque de défaillance thermique selon l'intensité et la durée | G3–G4 |
| Driver moteur | Surchauffe ou surintensité | Arrêt du driver par protection thermique, moteur(s) non alimenté(s) | G3 |
| Moteur avant | Blocage mécanique | Perte de mobilité d'une roue, déviation de trajectoire, incohérence possible de l'odométrie | G3 |
| Encodeur | Perte du signal | Odométrie incorrecte sur `/odom`, navigation dégradée | G2 |
| LiDAR | Absence de messages sur `/scan` | Navigation et évitement sans données. Peut aussi indiquer un problème logiciel (démarrage tardif, pont Gazebo) — ne pas conclure à une panne matérielle sans vérification | G3–G4 |
| LiDAR | Données incohérentes (NaN, points fixes) | Planification de trajectoire erronée, navigation dégradée | G3 |
| Liaison Raspberry Pi — ESP32 | Interruption de communication | Consignes moteurs potentiellement non transmises aux roues *(voir note 1)* | G3 |
| Watchdog ESP32 | Pas de consigne depuis > 300 ms | Arrêt des moteurs — comportement de sécurité attendu, mais un arrêt moteur n'est pas automatiquement un arrêt sûr *(à confirmer avec P3 et P4)* | À confirmer |
| Alimentation 5 V du Raspberry Pi | Tension instable ou insuffisante | Redémarrage du Raspberry Pi, interruption du diagnostic et de la navigation | G3 |
| Raspberry Pi 5 | Surcharge CPU | Latence accrue sur les boucles de contrôle, dégradation de la navigation *(voir note 2)* | G2 |
| AMCL / Nav2 | Perte de localisation | Trajectoire planifiée incorrecte, risque de collision *(voir note 3)* | G3 |
| Nœud `avoidance_node` | Crash ou arrêt inattendu | Absence de publication sur `/cmd_vel`, rover immobile ou dérive | G3 |

*(1) Un mécanisme de retour (heartbeat ou accusé de réception) de l'ESP32 vers le Raspberry Pi sera nécessaire pour confirmer l'état de la liaison — décision de conception à prendre avec William (P3).*  
*(2) La fréquence des publications sur `/scan` et `/odom` constitue un indicateur indirect. Une mesure directe de l'utilisation CPU serait plus fiable.*  
*(3) La covariance de localisation AMCL est publiée sur `/amcl_pose` — et non sur `/odom` qui est l'odométrie brute.*

---

*13 modes de défaillance analysés — 14 questions à poser à l'équipe RSL.*
