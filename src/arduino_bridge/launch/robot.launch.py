from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    # Este launch file inicia apenas o nó de ponte para o robô real
    serial_bridge_node = Node(
        package='arduino_bridge',
        executable='serial_bridge',
        name='serial_bridge_node',
        output='screen'
    )

    return LaunchDescription([
        serial_bridge_node,
    ])