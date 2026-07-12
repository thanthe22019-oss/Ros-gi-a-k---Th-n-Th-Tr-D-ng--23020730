#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState, Imu

class OrangeDashboard(Node):
    def __init__(self):
        super().__init__('orange_dashboard')
        # Bắt 2 luồng sóng cùng lúc
        self.sub_joint = self.create_subscription(JointState, '/joint_states', self.joint_cb, 10)
        self.sub_imu = self.create_subscription(Imu, '/imu/data', self.imu_cb, 10)
        
        self.joints = {}
        self.imu_accel = {'x': 0.0, 'y': 0.0, 'z': 0.0}
        
        # Màn hình radar quét 10 lần/giây (0.1s) để chữ không bị nháy
        self.timer = self.create_timer(0.1, self.display_radar)

    def joint_cb(self, msg):
        for i, name in enumerate(msg.name):
            self.joints[name] = msg.position[i]

    def imu_cb(self, msg):
        self.imu_accel['x'] = msg.linear_acceleration.x
        self.imu_accel['y'] = msg.linear_acceleration.y
        self.imu_accel['z'] = msg.linear_acceleration.z
    def display_radar(self):
        print('\033[H\033[J', end='')
        print("=======================================")
        print("  🛰️ TỔNG TRẠM CHỈ HUY ORANGE TANK 🛰️")
        print("=======================================")
        print("\n[HỆ THỐNG TIỀN ĐÌNH - IMU]")
        print(f" ⏏️ Trọng lực (Z) : {self.imu_accel['z']:>6.2f} m/s²")
        print(f" ↔️ Độ nghiêng (X): {self.imu_accel['x']:>6.2f}")
        print(f" ↕️ Độ chúc (Y)   : {self.imu_accel['y']:>6.2f}")
        
        print("\n[HỆ THẦN KINH - TAY MÁY]")
        for j in ['arm1', 'arm2', 'ef']:
            if j in self.joints:
                print(f" 🦾 {j:<4} : {self.joints[j]:>6.3f} rad")

        # THÊM ĐOẠN NÀY ĐỂ GỌI ENCODER BÁNH XE NÀY BÁC:
        print("\n[HỆ THỐNG TRUYỀN ĐỘNG - ENCODER BÁNH XE]")
        for j in ['rw1', 'rw2', 'lw1', 'lw2']:
            if j in self.joints:
                print(f" ⚙️ {j:<4} : {self.joints[j]:>6.3f} rad")
        print("=======================================")
def main():
    rclpy.init()
    rclpy.spin(OrangeDashboard())
    rclpy.shutdown()

if __name__ == '__main__':
    main()
