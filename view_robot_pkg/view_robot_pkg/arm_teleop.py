#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint
from builtin_interfaces.msg import Duration
from rclpy.parameter import Parameter
import sys, termios, tty

class ArmTeleop(Node):
    def __init__(self):
        super().__init__('arm_teleop')
        
        # 1. BẬT ĐỒNG BỘ THỜI GIAN VỚI GAZEBO (Tránh dội lệnh)
        self.set_parameters([Parameter('use_sim_time', Parameter.Type.BOOL, True)])
        self.publisher_ = self.create_publisher(JointTrajectory, '/arm_controller/joint_trajectory', 10)
        
        # 2. KHỞI TẠO GÓC AN TOÀN
        # Đặt arm2 ở 1.57 (gập 90 độ) để xe vừa vào Gazebo không bị đập tay xuống đất
        self.pos = {'arm1': 0.0, 'arm2': 1.57, 'ef': 0.0}
        self.step = 0.1 # Độ nhạy mỗi lần bấm phím

    # HÀM CHỐT CHẶN: Ép giá trị không bao giờ được vượt rào URDF
    def clamp(self, val, min_val, max_val):
        return max(min(val, max_val), min_val)

    def send_command(self):
        # 3. KIỂM DUYỆT GIỚI HẠN TRƯỚC KHI GỬI (Chống cứng khớp)
        self.pos['arm1'] = self.clamp(self.pos['arm1'], -1.57, 1.57) # Xoay vai
        self.pos['arm2'] = self.clamp(self.pos['arm2'], 0.0, 3.14)   # Gập khuỷu
        self.pos['ef']   = self.clamp(self.pos['ef'], -3.14, 3.14)   # Xoay/Ngóc nòng
        
        msg = JointTrajectory()
        # Dán tem thời gian hiện tại
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.joint_names = ['arm1', 'arm2', 'ef']
        
        point = JointTrajectoryPoint()
        point.positions = [self.pos['arm1'], self.pos['arm2'], self.pos['ef']]
        # Rút ngắn thời gian phản xạ xuống 0.2s để tay máy múa mượt hơn
        point.time_from_start = Duration(sec=0, nanosec=200000000) 
        
        msg.points.append(point)
        self.publisher_.publish(msg)
        
        # Hiển thị trực tiếp góc hiện tại lên Terminal
        print(f"\r[GÓC HIỆN TẠI] Vai xoay: {self.pos['arm1']:>5.2f} | Khuỷu gập: {self.pos['arm2']:>5.2f} | Nòng: {self.pos['ef']:>5.2f}   ", end='', flush=True)

    def run(self):
        print("🎮 BẢNG ĐIỀU KHIỂN TAY MÁY ORANGE V2 🎮")
        print("Phím A / D : Xoay vai trái / phải (arm1)")
        print("Phím W / S : Gập khuỷu lên / xuống (arm2)")
        print("Phím Q / E : Xoay nòng trái / phải (ef)")
        print("Bấm Ctrl+C để thoát\n")
        
        # Gửi lệnh ngay lần đầu tiên để tay máy vào thế chuẩn bị
        self.send_command()

        old_settings = termios.tcgetattr(sys.stdin)
        try:
            tty.setcbreak(sys.stdin.fileno())
            while rclpy.ok():
                key = sys.stdin.read(1).lower()
                if key == 'a': self.pos['arm1'] += self.step
                elif key == 'd': self.pos['arm1'] -= self.step
                elif key == 'w': self.pos['arm2'] += self.step
                elif key == 's': self.pos['arm2'] -= self.step
                elif key == 'q': self.pos['ef'] += self.step
                elif key == 'e': self.pos['ef'] -= self.step
                elif key == '\x03': break # Ctrl+C
                
                self.send_command()
        finally:
            termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
            print("\n[HỆ THỐNG ĐÃ NGẮT]")

def main():
    rclpy.init()
    node = ArmTeleop()
    node.run()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
