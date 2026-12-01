"""Launch the physical ORIGINES drone-only flight demonstration."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    pkg = get_package_share_directory('origines_drone')
    ros_gz_sim = get_package_share_directory('ros_gz_sim')
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(ros_gz_sim, 'launch', 'gz_sim.launch.py')),
        launch_arguments={'gz_args': '-r ' + os.path.join(pkg, 'worlds', 'drone_flight.sdf')}.items(),
    )
    return LaunchDescription([
        gazebo,
        Node(package='origines_drone', executable='flight_mission', output='screen'),
    ])
