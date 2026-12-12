import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'lab4_vision'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='user@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'image_publisher = lab4_vision.image_publisher:main',
        'image_publisher_video_test = lab4_vision.image_publisher_video_test:main',
        'detection_node = lab4_vision.detection_node:main',
        'pose_estimate = lab4_vision.pose_estimate:main',
        ],
    },
)
