# ORIGINES — Mission 001 : Terre-Air

Un rover au sol et, plus tard, un drone coopèrent pour naviguer intelligemment dans un bâtiment : le drone repère un passage bloqué, le rover change de chemin tout seul.

Projet développé en public par **RobotiqueStudio Labs (RSL)**.

## État actuel

- [x] Modèle 3D du rover (URDF) affiché dans RViz
- [x] Arène de simulation Gazebo avec obstacle
- [x] Le rover roule en simulation, piloté par ROS 2
- [x] LiDAR simulé
- [x] Évitement d'obstacle
- [ ] Navigation autonome (SLAM + Nav2)
- [ ] Construction du rover réel
- [x] Drone éclaireur — palier 1 : modèle Gazebo, mission autonome et contrat de coopération

## Contenu

| Paquet | Rôle |
|---|---|
| `origines_description` | Modèle URDF du rover, configuration RViz |
| `origines_sim` | Monde Gazebo (arène 4 x 4 m) et lanceur de simulation |
| `origines_control` | Évitement d’obstacle réactif à partir du LiDAR |
| `origines_drone` | Drone éclaireur, mission Terre-Air et replanification de démonstration |

## Environnement

- Ubuntu 26.04
- ROS 2 Lyrical Luth
- Gazebo Jetty (avec `ros-lyrical-ros-gz`)

## Lancer la simulation

```bash
cd ~/origines_ws && colcon build --symlink-install
source install/setup.bash
ros2 launch origines_sim sim.launch.py
```

Dans un second terminal, pour faire avancer le rover :

```bash
source ~/origines_ws/install/setup.bash
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"
```

## RSL Academy

Les collaborateurs apprennent en construisant Origines : un parcours par personne, chacun menant à une vraie pièce du rover ou du drone. Voir [`academy/`](academy/README.md) et [`CONTRIBUTEURS.md`](CONTRIBUTEURS.md).

## Démo Terre-Air — Log #15

```bash
cd ~/origines_ws && colcon build --packages-select origines_drone --symlink-install
source install/setup.bash
ros2 launch origines_drone cooperation_demo.launch.py
```

La démo exécute une mission sans commande humaine : décollage, observation de
la caisse, signalement, replanification, retour et atterrissage. La limite du
palier actuel est documentée dans `src/origines_drone/README.md` : le
planificateur de démonstration est testé et séparé afin de ne pas modifier la
pile Nav2 validée ; son raccordement direct au costmap est le palier suivant.

## Suivi du projet

Journal de bord publié sur LinkedIn : série « ORIGINES — Log #NN ».
