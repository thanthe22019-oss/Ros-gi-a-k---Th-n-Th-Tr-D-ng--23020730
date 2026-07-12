import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    IncludeLaunchDescription,
    SetEnvironmentVariable,
    RegisterEventHandler,
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    package_name = 'view_robot_pkg'
    pkg_share = get_package_share_directory(package_name)
    urdf_file = os.path.join(pkg_share, 'urdf', 'robot_description.urdf')
    world_file = os.path.join(pkg_share, 'world', 'empty.world')
    rviz_config_file = os.path.join(pkg_share, 'rviz', 'default_view.rviz')
    controllers_yaml = os.path.join(pkg_share, 'config', 'controllers.yaml')
    bridge_config = os.path.join(pkg_share, 'config', 'bridge.yaml')

    # Đọc nội dung file URDF và thay thế đường dẫn controller
    with open(urdf_file, 'r') as infp:
        robot_desc = infp.read()
    robot_desc = robot_desc.replace('CONTROLLERS_YAML_PATH', controllers_yaml)

    # Thiết lập đường dẫn để Gz Sim tìm thấy file Mesh (STL/DAE)
    pkg_parent = os.path.dirname(pkg_share)
    set_gz_resource_path = SetEnvironmentVariable(
        name='GZ_SIM_RESOURCE_PATH',
        value=pkg_parent
    )

    # Node: robot_state_publisher — publish TF từ URDF + /joint_states
    rsp_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{
            'robot_description': robot_desc,
            'use_sim_time': True
        }]
    )

    # Khởi chạy Gz Sim
    gz_sim_pkg = get_package_share_directory('ros_gz_sim')
    gz_sim = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(gz_sim_pkg, 'launch', 'gz_sim.launch.py')
        ),
        launch_arguments={'gz_args': ['-r ', world_file]}.items()
    )

    # Node: spawn robot (dùng 'create' từ ros_gz_sim)
    spawn_node = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'Assem1',
            '-x', '0.0',
            '-y', '0.0',
            '-z', '0.1'
        ],
        output='screen'
    )

    # Node: RViz2
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_file],
        parameters=[{'use_sim_time': True}]
    )

    # Node: ros_gz_bridge (nối Gz topics ↔ ROS topics)
    bridge_node = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        name='ros_gz_bridge',
        parameters=[{'config_file': bridge_config}],
        output='screen'
    )

    # Spawner: tự động kích hoạt joint_state_broadcaster
    # → publish /joint_states cho robot_state_publisher tính TF
    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['joint_state_broadcaster'],
        output='screen',
    )

    # Spawner: tự động kích hoạt arm_controller
    # → nhận lệnh từ arm_teleop qua JointTrajectory action
    arm_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        arguments=['arm_controller'],
        output='screen',
    )

    # Đảm bảo thứ tự: spawn robot xong → kích hoạt joint_state_broadcaster
    # → xong broadcaster → kích hoạt arm_controller
    delay_jsb_after_spawn = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=spawn_node,
            on_exit=[joint_state_broadcaster_spawner],
        )
    )

    delay_arm_after_jsb = RegisterEventHandler(
        event_handler=OnProcessExit(
            target_action=joint_state_broadcaster_spawner,
            on_exit=[arm_controller_spawner],
        )
    )

    return LaunchDescription([
        set_gz_resource_path,
        rsp_node,
        gz_sim,
        spawn_node,
        rviz_node,
        bridge_node,
        delay_jsb_after_spawn,
        delay_arm_after_jsb,
    ])
