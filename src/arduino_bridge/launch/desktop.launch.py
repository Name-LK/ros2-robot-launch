import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    pkg_arduino_bridge = get_package_share_directory('arduino_bridge')
    
    simulation = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_arduino_bridge, 'launch', 'robot_simulation.launch.py')),
        launch_arguments={'gui': 'false'}.items(),
    )

    teleop_keyboard_node = Node(
        package='teleop_twist_keyboard',
        executable='teleop_twist_keyboard',
        name='teleop_keyboard',
        output='screen',
        prefix='xterm -e' 
    )
    
    rviz_config_file = os.path.join(pkg_arduino_bridge, 'rviz', 'digital_twin.rviz')
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    return LaunchDescription([
        simulation,
        teleop_keyboard_node,
        rviz_node
    ])