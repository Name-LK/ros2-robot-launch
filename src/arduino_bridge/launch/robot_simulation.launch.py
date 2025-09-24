import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import Command, LaunchConfiguration

def generate_launch_description():
    # --- Configuração dos Pacotes ---
    pkg_arduino_bridge = get_package_share_directory('arduino_bridge')
    pkg_ros_gz_sim = get_package_share_directory('ros_gz_sim')

    # Argumento para controlar a GUI, vindo do desktop.launch.py
    gui_arg = DeclareLaunchArgument(
        name='gui', default_value='true', description='Flag to enable GUI')

    # Inicia o simulador Gazebo Garden
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_ros_gz_sim, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={'gz_args': '-r empty.sdf'}.items()
    )
    
    # --- CARREGANDO O CASTER_ROBOT ---

    # 1. Carrega o arquivo URDF do caster_robot para o RViz
    urdf_file_path = os.path.join(pkg_arduino_bridge, 'urdf', 'caster_robot.urdf')
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': open(urdf_file_path).read(),
            'use_sim_time': True 
        }]
    )

    # 2. Gera o caster_robot no Gazebo a partir do seu arquivo SDF
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-file', os.path.join(pkg_arduino_bridge, 'models', 'caster_robot', 'model.sdf'),
            '-name', 'caster_robot',
            '-allow_renaming', 'true'
        ],
        output='screen'
    )
    
    # Ponte de Comunicação ROS <-> Gazebo (não precisa mudar)
    gz_ros_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist@gz.msgs.Twist',
            '/odom@nav_msgs/msg/Odometry@gz.msgs.Odometry',
            '/joint_states@sensor_msgs/msg/JointState@gz.msgs.Model'
        ],
        remappings=[('/odom', 'odom')],
        output='screen'
    )

    return LaunchDescription([
        gui_arg,
        gz_sim,
        gz_ros_bridge,
        robot_state_publisher,
        spawn_entity
    ])