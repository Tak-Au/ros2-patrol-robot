import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration




def generate_launch_description():
    patrol_dir = get_package_share_directory('patrol')
    nav2_dir = get_package_share_directory('nav2_bringup')
    map_file = os.path.join(patrol_dir, 'maps', 'my_map.yaml')
    route_file = os.path.join(patrol_dir, 'config', 'route.yaml')
    rabbit_file = os.path.join(patrol_dir, 'models', 'rabbit.sdf')


    simulator = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(nav2_dir, 'launch', 'tb3_simulation_launch.py')),
        launch_arguments={'slam': 'False', 'map': map_file}.items(),
    )

    bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=['/world/default/set_pose@ros_gz_interfaces/srv/SetEntityPose'],
    )

    world_to_map = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        arguments=['--x', '-2.0', '--y', '-0.5',
                   '--frame-id', 'world', '--child-frame-id', 'map'],
    )

    patrol_node = Node(
        package='patrol',
        executable='patrol',
        parameters=[LaunchConfiguration('route')],
        output='screen',
        emulate_tty=True,
    )

    rabbit_node = Node(
        package='patrol',
        executable='rabbit',
        parameters=[LaunchConfiguration('route')],
        output='screen',
        emulate_tty=True,
    )

    rabbit_body = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-world', 'default',
            '-name', 'rabbit',
            '-file', rabbit_file,
            '-x','-0.55',
            '-y','-0.5',
        ],
        output = 'screen',

    )

    return LaunchDescription([
        DeclareLaunchArgument('route', default_value = route_file),
        SetEnvironmentVariable('QT_QPA_PLATFORM', 'xcb'),
        simulator,
        bridge,
        patrol_node,
        rabbit_node,
        rabbit_body,
        world_to_map,
    ])