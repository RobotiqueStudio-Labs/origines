# ORIGINES — Drone éclaireur (palier 1)

Ce paquet démarre la Mission 001 Terre-Air avec une démonstration ROS 2/Gazebo
reproductible, sans commande humaine. Le monde montre le rover, la caisse et
le quadricoptère noir/jaune avec ses cinq composants : cadre, quatre moteurs/
hélices, LiPo, contrôleur de vol et caméra/GPS (plus train d'atterrissage).

## Lancer

### Vol autonome réaliste — drone seul

Ce lancement est celui à filmer en premier. Il ouvre désormais une clairière :
sol herbeux, table de décollage en bois, ombres solaires et arbres 3D texturés
(Gazebo Fuel). Le drone ORIGINES noir/jaune attend sur la table. Il utilise les systèmes Gazebo
`MulticopterMotorModel` et `MulticopterVelocityControl` : quatre rotors,
poussée, gravité, inertie, IMU et odométrie sont simulés. La mission dure
29 secondes : autotest, décollage à environ 1,8 m, stationnaire, transit,
observation latérale, retour et atterrissage.

```bash
cd ~/origines_ws
colcon build --packages-select origines_drone --symlink-install
source install/setup.bash
ros2 launch origines_drone flight_demo.launch.py
```

Les arbres texturés sont récupérés depuis la bibliothèque officielle Gazebo
Fuel au premier lancement puis conservés dans le cache local. Une connexion
Internet est donc nécessaire une seule fois.

### Coopération Terre-Air

```bash
cd ~/origines_ws
colcon build --packages-select origines_drone --symlink-install
source install/setup.bash
ros2 launch origines_drone cooperation_demo.launch.py
```

En 10 secondes réelles (vitesse x2), le journal affiche et Gazebo anime :
décollage, transit, observation, signalement, replanification visible du
rover autour de la caisse, retour et atterrissage.

```bash
ros2 topic echo /drone/state
ros2 topic echo /scout/blocked_zone --once
ros2 topic echo /rover/cooperation_state --once
```

## Contrat de coopération validé ici

Le drone publie une zone bloquée sur `/scout/blocked_zone` (position x/y,
rayon en z, confiance dans `orientation.w`). Le planificateur de démonstration
produit `/rover/replanned_path`, qui contourne la caisse. Ce planificateur A*
est isolé et testé afin de ne pas modifier Nav2 ni le contrôleur rover déjà
validés.

## Limites honnêtes du palier 1

La machine à états et la détection de la caisse sont déterministes pour rendre
le scénario filmable et mesurable. Les deux modèles sont déplacés dans Gazebo
par son service `set_pose` ; ce n'est pas encore un contrôleur multicoptère ni
la dynamique roue-par-roue. Le prochain palier raccorde le message à une
couche d'obstacles Nav2 et remplace la détection déterministe par la caméra
simulée. GPS est modélisé mais non utilisé en intérieur.
