import os
from glob import glob
from setuptools import setup

package_name = 'arduino_bridge'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Inclui os launch files
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        # Inclui os modelos do Gazebo
        (os.path.join('share', package_name, 'models', 'my_robot'), glob('models/my_robot/*')),
        # Inclui os mundos
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*.world')),
        # Inclui os arquivos de configuração do RViz
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'serial_bridge = arduino_bridge.serial_bridge_node:main',
        ],
    },
)