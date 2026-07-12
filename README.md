# 🤖 ROS2 Tracked Robot - Xe Bánh Xích Mô Phỏng

ROS2 package mô phỏng **xe bánh xích (tracked robot)** với **tay máy 2 khớp revolute**, cùng 3 cảm biến: **LiDAR, IMU, Encoder** trên **Gazebo Sim** (Ignition/Harmonic).

## Tính Năng

- Điều khiển xe di chuyển qua `teleop_twist_keyboard` (skid-steer drive)
- Tay máy 3 khớp (arm1 + arm2 + ef) điều khiển bằng bàn phím
- Dashboard hiển thị realtime giá trị IMU và encoder
- Cảm biến LiDAR 360° (gpu_lidar) publish trên topic `/scan`
- Cảm biến IMU publish trên topic `/imu/data`
- ros2_control tích hợp với `joint_trajectory_controller` qua `gz_ros2_control`
- Bridge Gz ↔ ROS qua `ros_gz_bridge`

## Cấu Trúc Robot

```
dummy_root_link (fixed)
└── base_link (thân xe)
    ├── imu_Link (fixed - cảm biến IMU)
    ├── lidar_Link (fixed - cảm biến LiDAR)
    ├── rw1_Link (continuous - bánh phải trước)
    ├── rw2_Link (continuous - bánh phải sau)
    ├── lw1_Link (continuous - bánh trái trước)
    ├── lw2_Link (continuous - bánh trái sau)
    ├── tracked_trai_Link (fixed - xích trái)
    ├── tracked_phai_Link (fixed - xích phải)
    └── arm1_Link (revolute - vai xoay)
        └── arm2_Link (revolute - khuỷu gập)
            └── ef_Link (revolute - end effector)
```

## Cài Đặt Phụ Thuộc

```bash
sudo apt install ros-${ROS_DISTRO}-robot-state-publisher \
                 ros-${ROS_DISTRO}-joint-state-publisher-gui \
                 ros-${ROS_DISTRO}-rviz2 \
                 ros-${ROS_DISTRO}-ros-gz-sim \
                 ros-${ROS_DISTRO}-ros-gz-bridge \
                 ros-${ROS_DISTRO}-gz-ros2-control \
                 ros-${ROS_DISTRO}-joint-state-broadcaster \
                 ros-${ROS_DISTRO}-joint-trajectory-controller \
                 ros-${ROS_DISTRO}-teleop-twist-keyboard
```

## Hướng Dẫn Chạy Giả Lập

### Bước 1: Build package

```bash
cd <workspace_ros2>
colcon build --packages-select view_robot_pkg
source install/setup.bash
```

### Bước 2: Chạy Gazebo Sim + RViz

```bash
ros2 launch view_robot_pkg gazebo.launch.py
```

> **Lưu ý**: Lệnh này sẽ khởi chạy đồng thời: Gz Sim, robot_state_publisher, spawn robot, RViz2, và ros_gz_bridge.

### Bước 3: Điều khiển xe (terminal mới)

```bash
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

### Bước 4: Dashboard cảm biến (terminal mới)

```bash
source install/setup.bash
ros2 run view_robot_pkg orange_dashboard
```

### Bước 5: Điều khiển tay máy (terminal mới)

```bash
source install/setup.bash

# Controllers (joint_state_broadcaster + arm_controller) tự động kích hoạt khi launch.
# Chạy teleop tay máy
ros2 run view_robot_pkg arm_teleop
```

**Phím điều khiển tay máy:**
| Phím | Chức năng |
|------|-----------|
| A / D | Xoay vai trái / phải (arm1) |
| W / S | Gập khuỷu lên / xuống (arm2) |
| Q / E | Xoay nòng trái / phải (ef) |

## Chỉ Xem URDF trong RViz (không cần Gazebo)

```bash
ros2 launch view_robot_pkg view_robot.launch
```

## Video Hướng Dẫn

Hướng dẫn chuyển SolidWorks sang URDF cho ROS2:
https://www.youtube.com/watch?v=JdZJP3tGcA4&feature=youtu.be
