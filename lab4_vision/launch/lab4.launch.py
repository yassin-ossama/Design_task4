
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():

    image_publisher = Node(
        package='lab4_vision',
        executable='image_publisher',
        name='image_publisher',
        output='screen',
    )

    detection_node = Node(
        package='lab4_vision',
        executable='detection_node',
        name='detection_node',
        output='screen',
    )

    pose_estimate = Node(
        package='lab4_vision',
        executable='pose_estimate',
        name='pose_estimate',
        output='screen',
    )

    return LaunchDescription([
        image_publisher,
        detection_node,
        pose_estimate
    ])
