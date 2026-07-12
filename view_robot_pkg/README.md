# view_robot_pkg
## Xe Bánh Xích Mô Phỏng trên ROS2 / Gazebo

ROS2 package mô phỏng **xe bánh xích (tracked robot)** với **tay máy 2 khớp revolute**, cảm biến LiDAR, IMU và Encoder.

Xem hướng dẫn chi tiết tại [README gốc](../README.md).

## Quick Start

```bash
# Chạy giả lập Gazebo + RViz
ros2 launch view_robot_pkg gazebo.launch.py

# Chỉ xem URDF trong RViz (không cần Gazebo)
ros2 launch view_robot_pkg view_robot.launch
```

## Dependencies

```bash
sudo apt install ros-${ROS_DISTRO}-rviz2 \
                 ros-${ROS_DISTRO}-joint-state-publisher-gui \
                 ros-${ROS_DISTRO}-robot-state-publisher \
                 ros-${ROS_DISTRO}-gazebo-ros \
                 ros-${ROS_DISTRO}-gazebo-ros2-control
```

## Related YouTube Video
Hướng dẫn chuyển SolidWorks sang URDF cho ROS2:
https://www.youtube.com/watch?v=JdZJP3tGcA4&feature=youtu.be
