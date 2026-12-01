from glob import glob
from setuptools import find_packages, setup

package_name = 'origines_drone'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/worlds', glob('worlds/*.sdf')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Eures Eric',
    maintainer_email='zhoueures@gmail.com',
    description='ORIGINES Mission 001 - drone eclaireur',
    license='Apache-2.0',
    entry_points={'console_scripts': [
        'scout_mission = origines_drone.scout_mission:main',
        'cooperation_planner = origines_drone.cooperation_planner:main',
        'flight_mission = origines_drone.flight_mission:main',
    ]},
)
