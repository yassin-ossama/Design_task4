
from launch import LaunchDescription
from launch_ros.actions import Node
import os


def generate_launch_description():

    # Get the video path from the home directory
    video_path = os.path.expanduser(
        '~/Mechatronics/Design/Assignment4/lab4_ws/videos/video_test.mp4'
    )

    image_publisher = Node(
        package='lab4_vision',
        executable='image_publisher_video_test',
        name='image_publisher',
        output='screen',
        parameters=[{'source': video_path}],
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
