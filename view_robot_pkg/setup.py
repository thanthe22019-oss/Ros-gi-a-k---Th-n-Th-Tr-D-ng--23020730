from setuptools import find_packages, setup
from glob import glob

package_name = 'view_robot_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # TỰ ĐỘNG GOM TẤT CẢ FILE LAUNCH MỚI NHẤT
        ('share/' + package_name + '/launch', glob('launch/*.py')),
        ('share/' + package_name + '/launch', glob('launch/*.launch')),
        # ĐƯA BẢN ĐỒ URDF VÀO
        ('share/' + package_name + '/urdf', ['urdf/robot_description.urdf']),
        ('share/' + package_name + '/rviz', ['rviz/default_view.rviz']),
        # GOM TOÀN BỘ MESH
        ('share/' + package_name + '/meshes', glob('meshes/*')),
        # MANG THEO FILE CONFIG CỦA ROS2_CONTROL
        ('share/' + package_name + '/config', glob('config/*.yaml')),
        # MANG THEO WORLD FILE CHO GAZEBO
        ('share/' + package_name + '/world', glob('world/*.world')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='apostolos-ubuntu-pc',
    maintainer_email='apostolos-ubuntu-pc@todo.todo',
    description='Orange Tank Robot Package',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'orange_dashboard = view_robot_pkg.orange_dashboard:main',
            'arm_teleop = view_robot_pkg.arm_teleop:main',
        ],
    },
)
