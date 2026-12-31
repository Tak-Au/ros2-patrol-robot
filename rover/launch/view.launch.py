import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node
import xacro


def generate_launch_description():
    rover_dir = get_package_share_directory('rover')
    urdf_file = os.path.join(rover_dir, 'urdf', 'rover.urdf.xacro')
    description = xacro.process_file(urdf_file).toxml()

    state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': description}],
    )

    joints = Node(
        package='joint_state_publisher',
        executable='joint_state_publisher',
    )

    rviz = Node(package='rviz2', executable='rviz2')

    return LaunchDescription([
        state_publisher,
        joints,
        rviz,
    ])