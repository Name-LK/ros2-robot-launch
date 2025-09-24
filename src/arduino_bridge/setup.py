import os
from glob import glob
from setuptools import setup

package_name = 'arduino_bridge'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        # Arquivos padrão do ROS 2
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),

        # Inclui todos os arquivos de lançamento (launch files)
        (os.path.join('share', package_name, 'launch'), glob(os.path.join('launch', '*launch.[pxy][yma]*'))),
        
        # Inclui arquivos de URDF, mundos e configuração do Rviz
        (os.path.join('share', package_name, 'urdf'), glob('urdf/*')),
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*')),
        (os.path.join('share', package_name, 'rviz'), glob('rviz/*')),

        # --- Inclusão dos modelos do Gazebo ---
        # É crucial incluir as subpastas como 'meshes' explicitamente.
        
        # Modelo: caster_robot
        (os.path.join('share', package_name, 'models', 'caster_robot'), glob('models/caster_robot/*.*')),
        (os.path.join('share', package_name, 'models', 'caster_robot', 'meshes'), glob('models/caster_robot/meshes/*.*')),

        # Modelo: simple_bot
        (os.path.join('share', package_name, 'models', 'simple_bot'), glob('models/simple_bot/*.*')),
        (os.path.join('share', package_name, 'models', 'simple_bot', 'meshes'), glob('models/simple_bot/meshes/*.*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    # TODO: Atualize com suas informações
    maintainer='seu_nome',
    maintainer_email='seu@email.com',
    description='Pacote para conectar ROS 2 a um robô com Arduino e seu gêmeo digital.',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'serial_bridge = arduino_bridge.serial_bridge_node:main',
        ],
    },
)