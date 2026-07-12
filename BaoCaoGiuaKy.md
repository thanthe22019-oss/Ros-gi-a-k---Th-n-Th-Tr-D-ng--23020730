## **TRƯỜNG ĐẠI HỌC CÔNG NGHỆ KHOA ĐIỆN TỬVIỄN THÔNG** 

**Thân ThếTrí Dũng Mã sinh viên: 23020730** 

## **BÁO CÁO GIỮKỲ** 

**Môn học: Môn học: Lập trình Robot với Ros** 

**– HÀ NỘI 2026** 

## **Mục lục** 

|**1**|**Giới **|**thiệu đềtài**|**3**|
|---|---|---|---|
||1.1|Phương án điều khiển. . . . . . . . . . . . . . . . . . . . . . . . . .|3|
||1.2|Tay máy . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|4|
||1.3|Hệthống công tác và Cảm biến . . . . . . . . . . . . . . . . . . . .|4|
|**2**|**Quá **|**trình thiết kếvà Lập trình**|**6**|
||2.1|Thiết kếmô hình 3D và Chuẩn hóa URDF . . . . . . . . . . . . . .|6|
|||2.1.1<br>Xửlý điểm gốc tọa độ(Root Link) . . . . . . . . . . . . . .|6|
||2.2|Nhúng hệthống điều khiển và Cảm biến (Gazebo Plugins) . . . . .|7|
|||2.2.1<br>Hệthống truyền động bánh xích. . . . . . . . . . . . . . . .|7|
|||2.2.2<br>Hệthống điều khiển Tay máy (ROS 2 Control)<br>. . . . . . .|8|
|||2.2.3<br>Tích hợp Cảm biến LiDAR và IMU . . . . . . . . . . . . . .|9|
|||2.2.4<br>Cấu trúc tổng thểcủa Package<br>. . . . . . . . . . . . . . . .|11|
|||2.2.5<br>Cấu trúc tổng thểcủa package . . . . . . . . . . . . . . . . .|12|
|||2.2.6<br>Cấu trúc cây động học (Kinematic Tree) của file URDF. . .|13|
|||2.2.7<br>Giải phẫu cấu trúc XML của tệp URDF trích xuất<br>. . . . .|16|
|**3**|**Kết **|**quảthu được**|**19**|
||3.1|Khởi chạy chương trình . . . . . . . . . . . . . . . . . . . . . . . . .|19|
||3.2|Hiển thịtrong mô phỏng . . . . . . . . . . . . . . . . . . . . . . . .|19|
|**4**|**Kết **|**luận**|**22**|
||4.1|Đã thực hiện<br>. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .|22|
||4.2|Công việc cần hoàn thiện. . . . . . . . . . . . . . . . . . . . . . . .|22|
||4.3|Lỗi liên quan đến việc xuất URDF<br>. . . . . . . . . . . . . . . . . .|24|
|||4.3.1<br>Lỗi quan hệcấu trúc cây - tay máy . . . . . . . . . . . . . .|24|
|||4.3.2<br>Lỗi quan hệcấu trúc cây - xích<br>. . . . . . . . . . . . . . . .|27|



1 

|4.4|Lỗi liên quan đến mô phỏng trên gazebo . . . . . . . . . . . . . . .|Lỗi liên quan đến mô phỏng trên gazebo . . . . . . . . . . . . . . .|29|
|---|---|---|---|
||4.4.1|Lỗi nổvật lý của agv cũng như không hiên agv khi nhét vô||
|||mô phỏng vật lý gazebo<br>. . . . . . . . . . . . . . . . . . . .|29|
||4.4.2|Lỗi lidar không nhận diện được vật thể. . . . . . . . . . . .|32|
||4.4.3|Lỗi lidar không nhận diện được vật thể. . . . . . . . . . . .|34|
|4.5|Thành|phẩm sau cùng cũng như link github sản phẩm<br>. . . . . . .|34|



2 

## **Chương 1** 

## **Giới thiệu đềtài** 

Trong bối cảnh tựđộng hóa công nghiệp và logistics đang phát triển mạnh mẽ, Robot tựhành (AGV - Automated Guided Vehicle) đóng vai trò then chốt trong việc vận chuyển hàng hóa linh hoạt. Đềtài giữa kỳđược lựa chọn là thiết kế, mô phỏng và điều khiển một hệthống AGV sửdụng cơ cấu di chuyển bằng bánh xích, kết hợp với tay máy công nghiệp 2 bậc tựdo (2-DOF) trên nền tảng hệđiều hành Robot (ROS 2 Humble). 

## **1.1 án điều khiển Phương** 

Với yêu cầu robot di chuyển bằng bánh xích, sau khi tham khảo các plugin khác nhau, em quyếđịnh lựa chọn phương thức skid-steering cho mô phỏng robot bánh xích vì các lí do sau: **Skid-Steering** (lái trượt) thay vì Differential Drive (vi sai) thông thường. 

- **Bản chất vật lý:** Không giống như xe ô tô có hệthống lái (Ackermann) chuyển hướng bằng cách bẻgóc bánh xe, xe bánh xích chuyển hướng bằng cách tạo ra sựchênh lệch vận tốc giữa dải xích bên trái và bên phải. Khi đó, sựtrượt (slippage) giữa xích và mặt đất sẽsinh ra mô-men xoay thân xe. 

- **Mô hình toán học:** Gọi _v_ là vận tốc tịnh tiến, _ω_ là vận tốc góc của xe. Khi đó, vận tốc của dải xích hai bên ( _vR_ , _vL_ ) được tính toán thông qua bán kính bánh dẫn động _r_ và khoảng cách giữa hai dải xích _B_ : 

**==> picture [193 x 27] intentionally omitted <==**

3 

- **Ưu điểm trong mô phỏng:** Mô hình Skid-Steering của Gazebo xửlý rất tốt các ma sát trượt và tựđộng tính toán tâm quay tức thời (ICR - Instantaneous Center of Rotation), giúp robot bám đường tốt và có khảnăng quay tại chỗ (Zero-radius turn) ổn định. 

Hình 1.1: Minh hoạđộng học Skid-Steering. 

## **1.2 Tay máy** 

Hệthống được trang bịmột tay máy cơ khí với cấu trúc hai bậc tựdo (2-DOF), hỗtrợrobot thực hiện các thao tác tương tác vật lý và xửlý vật thểlinh hoạt trong không gian mô phỏng 

Hình 1.2: Mô hình cánh tay robot 2 khớp xoay. 

## **1.3 Hệthống công tác và Cảm biến** 

- **Tay máy 2-DOF:** Gồm 2 khớp quay (Revolute joint) đóng vai trò như khớp vai và khớp khuỷu, kết hợp với một nòng súng/tay gắp (End-effector) ởđầu 

4 

cuối. Tay máy cho phép AGV tương tác vật lý với môi trường xung quanh. 

- **LiDAR (Light Detection and Ranging):** Cảm biến quét tia laser 360 độ. Đây là cảm biến sống còn đểthực hiện thuật toán SLAM (Xây dựng bản đồ) và Navigation (Tránh vật cản động) trong không gian 2D. 

- **IMU (Inertial Measurement Unit):** Cảm biến đo lường quán tính (gồm con quay hồi chuyển và gia tốc kế). Nhiệm vụcủa IMU là cung cấp thông tin vềđộnghiêng (Roll, Pitch), hướng la bàn (Yaw) và gia tốc tuyến tính để tính toán thăng bằng cho robot, đặc biệt khi đi qua địa hình gồghề. 

- **Encoder:** Bộmã hóa vòng quay được giảlập trực tiếp trên các khớp bánh xe thông qua `joint_state_broadcaster` , giúp cung cấp dữliệu Odometry (đo lường quãng đường) đểrobot biết mình đã di chuyển được bao xa. 

5 

## **Chương 2 Quá trình thiết kếvà Lập trình** 

## **2.1 Thiết kếmô hình 3D và Chuẩn hóa URDF** 

Robot được thiết kếnguyên bản trên phần mềm CAD (SolidWorks), sau đó trích xuất các thành phần cơ khí (Links) dưới dạng lưới `.STL` . Quá trình định nghĩa khung xương động học được viết bằng ngôn ngữXML thông qua chuẩn **URDF** (Unified Robot Description Format) bằng Plugins SolidWorks to URDF Exporter. 

Hình 2.1: Mô hình agv trong solid. 

## **2.1.1 Xửlý điểm gốc tọa độ(Root Link)** 

Một vấn đềkinh điển trong Gazebo là nếu liên kết gốc ( `base_link` ) được gán khối lượng và quán tính, hệthống mô phỏng vật lý có thểbịvăng (Crash). Đểkhắc phục, em đã thiết lập một liên kết ảo `dummy_root_link` không có thuộc tính vật lý, nối cốđịnh với thân xe thực sự. 

Listing 2.1: Khởi tạo liên kết gốc ảo chống lỗi vật lý cho Gazebo 

`<link name= " dummy_root_link " />` 

6 

`<joint name= "dummy_joint" type= "fixed" > <parent link= " dummy_root_link " /> <child link= "base_link" /> <origin xyz= "0 0 0.06" rpy= "0 0 0" /> </joint >` 

Hình 2.2: Mô hình được mô phỏng bởi Gazebo. 

## **2.2 Nhúng hệthống điều khiển và Cảm biến (Gazebo Plugins)** 

## **2.2.1 Hệthống truyền động bánh xích** 

Do xích là một cơ cấu mảng phức tạp, việc mô phỏng chi tiết từng mắt xích sẽgây quá tải tài nguyên tính toán. Giải pháp tối ưu là sửdụng bánh xe ảo ở4 góc và dùng plugin `libgazebo_ros_diff_drive.so` cấu hình dạng 4 bánh (Skid Steer) đểbao bọc chuyển động. 

Listing 2.2: Cấu hình Plugin truyền động Skid-Steering 

`<gazebo > <plugin name= ' skid_steer_drive ' filename= ' libgazebo_ros_diff_drive .so ' > <ros> <remapping >cmd_vel:=cmd_vel </remapping > <remapping >odom:=odom </remapping > </ros> <update_rate >50</update_rate > <num_wheel_pairs >2</ num_wheel_pairs > <left_joint >lw1</left_joint >` 

7 

```
<right_joint >rw1</right_joint >
```

```
<left_joint >lw2</left_joint >
```

```
<right_joint >rw2</right_joint >
```

```
<wheel_separation >0.12 </ wheel_separation >
```

```
<wheel_diameter >0.066 </ wheel_diameter >
```

```
<max_wheel_torque >20</ max_wheel_torque >
```

```
<publish_odom >true </publish_odom >
```

```
<odometry_frame >odom </ odometry_frame >
```

```
<robot_base_frame >dummy_root_link </ robot_base_frame >
</plugin >
```

```
</gazebo >
```

## **2.2.2 Hệthống điều khiển Tay máy (ROS 2 Control)** 

Khác với ROS 1 điều khiển trực tiếp qua plugin, hệthống tay máy được thiết kếchuyên nghiệp hơn bằng **ros2_control** . Các khớp `arm1` , `arm2` , `ef` được đăng ký các Giao diện phần cứng (Hardware Interfaces) bao gồm `command_interface` (nhận lệnh vịtrí) và `state_interface` (đọc phản hồi góc quay). Dữliệu này được xửlý bởi bộnão `joint_trajectory_controller` . 

Listing 2.3: Khai bao Hardware Interface cho ros2_control 

```
<ros2_controlname=" GazeboSystem"type="system">
<hardware >
<plugin >gazebo_ros2_control /GazeboSystem </plugin >
</hardware >
<jointname="arm1">
<command_interfacename="position">
<paramname="min"> -1.57</param >
<paramname="max">1.57 </param >
</ command_interface >
<state_interfacename="position"/>
<state_interfacename="velocity"/>
</joint >
</ ros2_control >
```

8 

## **2.2.3 Tích hợp Cảm biến LiDAR và IMU** 

Hai cảm biến sống còn được nhúng trực tiếp vào các thẻ `<gazebo reference="...">` . Tần sốlấy mẫu (Update Rate) của LiDAR được đặt ởmức 10Hz với 360 tia quét, trong khi IMU được đặt ở30Hz đểđảm bảo phản hồi thăng bằng thời gian thực. 

Listing 2.4: Khai báo cảm biến cho gazebo 

```
<gazeboreference="lidar_Link">
<sensorname="lidar_sensor"type="ray">
<always_on >true </always_on >
<visualize >true </visualize >
<update_rate >10</update_rate >
```

```
<ray>
<scan >
<horizontal >
<samples >360</samples >
<resolution >1.0</resolution >
<min_angle > -3.14159 </min_angle >
<max_angle >3.14159 </max_angle >
</horizontal >
</scan >
<range >
<min>0.15 </min>
<max>8.0</max>
<resolution >0.015 </resolution >
</range >
<noise >
<type >gaussian </type >
<mean >0.0</mean >
<stddev >0.01 </stddev >
</noise >
</ray>
```

```
<pluginname="lidar_plugin"filename="
libgazebo_ros_ray_sensor .so">
<ros>
<remapping >~/ out:=scan </remapping >
```

9 

```
</ros>
<output_type >sensor_msgs/LaserScan </output_type >
<frame_name >lidar_Link </frame_name >
</plugin >
</sensor >
```

```
</gazebo >
```

```
<gazeboreference="imu_Link"><gravity >true </gravity >
<sensorname="imu_sensor"type="imu">
<always_on >true </always_on >
<update_rate >50</update_rate >
<visualize >true </visualize ><pluginname="imu_plugin"
filename=" libgazebo_ros_imu_sensor .so">
<ros>
<remapping >~/ out:=imu/data </remapping >
</ros>
<frame_name >imu_Link </frame_name >
```

```
<initial_orientation_as_reference >false </
initial_orientation_as_reference >
</plugin >
<pose >000000</pose >
```

```
</sensor >
</gazebo >
```

**Cơ chếtích hợp encoder trong ROS 2 (Gazebo):** Trong không gian mô phỏng, dữliệu Encoder được giảlập với độchính xác cao thông qua kiến trúc `ros2_control` . Các khớp động lực học được khai báo thuộc tính `<state_interface>` (đọc vịtrí và vận tốc) trong file định nghĩa URDF. Dữliệu này sau đó được thu thập, đóng gói bởi node `joint_state_broadcaster` và phát liên tục (publish) lên mạng lưới ROS thông qua topic `/joint_states` với tần sốcao (50Hz - 100Hz), đảm bảo tính thời gian thực cho hệthống. 

Listing 2.5: code dành cho encode trong node 

|`print("\n[ H`<br>`T H NG`<br>`T R U Y N`<br>`NG`|`print("\n[ H`<br>`T H NG`<br>`T R U Y N`<br>`NG`|`print("\n[ H`<br>`T H NG`<br>`T R U Y N`<br>`NG`|`- ENCODER`|
|---|---|---|---|
|`B`<br>`N H`|`XE]")`|||
|`for j in `|`['rw1 ', 'rw2 ', `|`'lw1 ', 'lw2 ']:`||
|`if j `|`in self.joints:`|||
||`print(f"`|`{j:<4} : {self.joints[j`||



10 

```
]: >6.3f}rad")
```

## **2.2.4 Cấu trúc tổng thểcủa Package** 

Dựán được xây dựng theo kiến trúc chuẩn của một gói ROS 2 sửdụng ngôn ngữ Python ( `ament_python` ). Dưới đây là phân tích chi tiết chức năng của các thư mục và tệp tin cấu trúc lõi trong `view_robot_pkg` : 

11 

Hình 2.3: Mô hình được mô phỏng bởi Gazebo. 

## **2.2.5 Cấu trúc tổng thểcủa package** 

- **Các thư mục tựsinh (build/, install/, log/):** Được tạo ra tựđộng khi hệthống thực thi lệnh `colcon build` . Thư mục `install/` đóng vai trò chứa các tệp thực thi sau khi đã được đóng gói và cấp quyền môi trường. 

12 

- **config/:** Chứa các tệp tin cấu hình thông sốkỹthuật dạng `.yaml` . Cụthểở đây là `controllers.yaml` dùng đểđịnh nghĩa hệthống `ros2_control` , quy định tần sốhoạt động và cấu hình các bộđiều khiển tay máy và cảm biến. 

- **launch/:** Thư mục đặc biệt quan trọng chứa các kịch bản khởi chạy ( `.launch.py` ). Thay vì phải gọi từng node riêng lẻ, các tệp launch như `gazebo.launch.py` giúp khởi động đồng thời cảhệthống mô phỏng vật lý (Gazebo), trực quan hóa (RViz 2) và nạp tệp URDF lên không gian ROS chỉbằng một câu lệnh. 

- **meshes/:** Kho lưu trữtài nguyên hình học 3D. Chứa toàn bộcác lưới bề mặt dưới định dạng `.STL` (như `base_link.STL` , `arm1_Link.STL` , v.v.) được trích xuất từphần mềm CAD đểkhoác lên khung xương của robot. 

- **urdf/:** Chứa tệp tin cốt lõi `robot_description.urdf` . Đây là tệp tin XML định nghĩa toàn bộcây động học (Kinematic Tree), khối lượng vật lý, ma-trận quán tính và vịtrí gắn các plugin cảm biến. 

- **view_robot_pkg/ (Thư mục mã nguồn):** Đặc trưng của ROS 2 Python Package. Đây là nơi chứa các mã nguồn điều khiển trực tiếp (Node) viết bằng Python (tương đương với thư mục `scripts/` ởcác phiên bản cũ). 

- **world/:** Nơi chứa tệp cấu hình không gian vật lý `empty.world` , cung cấp ánh sáng, trọng lực và sàn phẳng cho phần mềm giảlập Gazebo. 

- **Tệp tin hệthống (package.xml, setup.py, setup.cfg):** Bộba tệp cấu hình bắt buộc. `package.xml` khai báo các thư viện phụthuộc (dependencies) như `rclpy` , `ros2_control` . Tệp `setup.py` hoạt động như một trình biên dịch và đóng gói, xác định đường dẫn sao chép các tệp `launch` , `meshes` , `urdf` vào không gian thực thi. 

## **2.2.6 Cấu trúc cây động học (Kinematic Tree) của file URDF** 

Mô hình robot được thiết kếtrên phần mềm CAD (SolidWorks) và sửdụng plugin SW2URDF (SolidWorks to URDF Exporter) đểtrích xuất hệthống tọa độthành mã nguồn XML ( `robot_description.urdf` ). Dựa vào thiết lập cây thư mục trích xuất, cấu trúc phân cấp (Parent-Child) của hệthống được định nghĩa chặt chẽ bao gồm 4 nhánh chính: 

13 

Hình 2.4: Cấu trúc cây động học của robot trên công cụSW2URDF. 

## **1. Liên kết gốc và Thân xe (Base Component):** 

- `base_link` : Đóng vai trò là trung tâm tọa độvật lý của toàn bộrobot. Mọi bộphận khác đều phân nhánh trực tiếp hoặc gián tiếp từliên kết này. 

## **2. Hệthống truyền động (Bánh xe và Xích):** 

- **Bánh xe chủđộng:** Bao gồm 4 liên kết `rw1_Link, rw2_Link, lw1_Link, lw2_Link` được gắn vào thân xe thông qua các khớp quay liên tục ( `continuous` ). Trục quay được chỉđịnh là trục Z ( `<axis xyz="0 0 1"/>` ) đểmô phỏng sự lăn của bánh. 

14 

   - **Dải xích ảo:** Gồm `tracked_trai_Link` và `tracked_phai_Link` được gắn cốđịnh ( `fixed` ) vào thân. Khối lượng của hai dải xích này được cốtình thiết lập bằng 0 ( `<mass value="0"/>` ) nhằm mục đích thuần hiển thị(visual), giúp động cơ Gazebo không bịquá tải khi tính toán ma sát phức tạp của mắt xích. 

**3. Hệthống cơ cấu chấp hành (Tay máy 2-DOF):** Hình thành một chuỗi 

động học mở(Open Kinematic Chain) phân cấp nối tiếp nhau: 

   - `arm1_Link` (Khớp vai): Nối với thân xe qua khớp `revolute` , bịgiới hạn góc quay trong khoảng an toàn _±_ 1 _._ 57 rad đểtránh va đập vào gầm xe. 

   - `arm2_Link` (Khớp khuỷu): Phân nhánh từ `arm1_Link` qua khớp `revolute` , cho phép gập duỗi từ 0 đến 3 _._ 14 rad. 

   - `ef_Link` (Khớp tác động cuối/Nòng súng): Phân nhánh từ `arm2_Link` . 

   **4. Hệthống cảm biến (Sensors):** 

   - `imu_Link` và `lidar_Link` đều được khai báo bằng khớp `fixed` trực tiếp vào `base_link` . Việc gắn cốđịnh cứng này đảm bảo hệquy chiếu dữliệu quét (LaserScan) và dữliệu quán tính (IMU) luôn đồng bộtuyệt đối với tọa độ của thân xe, là cơ sởtoán học bắt buộc cho các thuật toán nội suy Odometry và xây dựng bản đồ(SLAM). 

Hình 2.5: Hình ảnh hoàn chỉnh cây động học của robot trên công cụSW2URDF. 

15 

## **2.2.7 Giải phẫu cấu trúc XML của tệp URDF trích xuất** 

Khi được trích xuất từphần mềm SolidWorks, mỗi thành phần của robot (Link) và mối liên kết (Joint) được cấu trúc hóa theo các thẻXML tiêu chuẩn. Việc hiểu rõ cấu trúc này là bắt buộc đểcó thểtinh chỉnh các thông sốvật lý và cảm biến mà phần mềm CAD chưa xửlý hoàn thiện. 

**1. Cấu trúc thẻ<link> (Thành phần vật lý):** Mỗi Link trong file URDF của chiến thần Orange gồm ba khối dữliệu chính: 

- `<visual>` : Định nghĩa diện mạo của robot. Thẻnày chứa đường dẫn tới file lưới `.STL` trong thư mục `meshes/` . Đây là phần mắt chúng ta thấy trong Gazebo và RViz. 

- `<collision>` : Định nghĩa vùng va chạm vật lý. Đểtối ưu hóa hiệu năng, vùng va chạm thường được bao bọc đơn giản hơn so với mô hình hiển thị nhưng vẫn phải đảm bảo bao quát đủthểtích thực của linh kiện. 

- `<inertial>` : Trái tim vật lý của robot. Bao gồm trọng tâm ( `origin` ), khối lượng ( `mass` ) và ma-trận quán tính ( `inertia` ). _Lưu ý kỹthuật: Ma-trận quán tính trích xuất từCAD thường rất phức tạp; trong đồán này, các giá trịquán tính của bánh xe đã được hiệu chỉnh vềdạng đường chéo (_ _`ixx, iyy, izz` ) đểtăng độổn định cho engine vật lý ODE._ 

**2. Cấu trúc thẻ<joint> (Hệthần kinh vận động):** ThẻJoint thiết lập mối quan hệgiữa hai Link (Parent và Child). Trong URDF của robot, có hai loại khớp quan trọng: 

- **Khớp xoay giới hạn (revolute):** Áp dụng cho `arm1` và `arm2` . Cấu trúc này bắt buộc phải có thẻ `<limit>` đểquy định góc quay tối đa và tối thiểu (ví dụ: khớp khuỷu `arm2` giới hạn từ 0 đến 3 _._ 14 rad). 

- **Khớp xoay liên tục (continuous):** Áp dụng cho 4 bánh xe ( `rw1, lw1...` ), cho phép bánh xe quay vô hạn quanh trục dẫn động. 

**3. Thẻ<transmission> và <gazebo>:** Đây là các thẻ"mởrộng"được bổ sung sau quá trình export: 

- `<transmission>` : Đóng vai trò là cầu nối giữa bộphận cơ khí và động cơ ảo. Nó khai báo loại phần cứng điều khiển ( `PositionJointInterface` ) để `ros2_control` có thể"nhận lệnh"và truyền lực vào khớp. 

16 

- `<gazebo>` : Chứa các thuộc tính riêng cho môi trường mô phỏng như màu sắc hiển thị( `Gazebo/Orange` , `Gazebo/Black` ) và các plugin cảm biến LiDAR, IMU. 

Listing 2.6: Code cơ bản của 1 link trong urdf 

```
<link
name="base_link">
<inertial >
<origin
xyz=" -3.4184E-05-2.1627E-130.020987"
rpy="000"/>
<mass
value="3"/>
<inertia
ixx="0.5"
ixy="0"
ixz="0"
iyy="0.08"
iyz="0"
izz="0.05"/>
</inertial >
<visual >
<origin
xyz="000"
rpy="000"/>
<geometry >
<mesh
filename="package: // view_robot_pkg /meshes/
base_link.STL"/>
</geometry >
<material
name="">
<color
rgba="10.949020.898041"/>
</material >
</visual >
<collision >
<origin
```

17 

```
xyz="000"
rpy="000"/>
<geometry >
<mesh
filename="package: // view_robot_pkg /meshes/
base_link.STL"/>
</geometry >
</collision >
</link >
```

18 

## **Chương 3** 

## **Kết quảthu được** 

## **3.1 Khởi chạy chương trình** 

Tiến hành khởi chạy các file launch và quan sát các node hoạt động. 

Hình 3.1: Khởi chạy chương trình. 

## **3.2 Hiển thịtrong mô phỏng** 

Robot được load thành công vào Gazebo và RVIZ với đầy đủcác trục toạđộvà cảm biến hoạt động ổn định. 

19 

Hình 3.2: Robot hiển thịtrong Gazebo. 

Hình 3.3: Robot hiển thịtrong RVIZ. 

20 

Hình 3.4: Các thông sốcủa của cảm biến imu và encoder. 

21 

## **Chương 4** 

## **Kết luận** 

## **4.1 Đã thực hiện** 

- Thiết kếthành công mô hình 3D cho robot bánh xích tích hợp tay máy 2 bậc tựdo. 

- Cấu hình thành công môi trường mô phỏng trên Gazebo và trực quan hóa qua RVIZ. 

- Điều khiển được robot di chuyển các bánh và tay máy thông qua Teleop. 

- Thu thập và hiển thịđược kết quảdữliệu từcác cảm biến. 

## **4.2 Công việc cần hoàn thiện** 

- Điều khiển di chuyển bánh xe của robot chính xác hơn trong các quỹđạo hẹp. 

- Cải tiến cách di chuyển của các khớp tay máy và hệtruyền động đểrobot không bịkhựng hay giật cục khi tăng tốc. 

22 

23 

## **Các lỗi phát sinh trong quá trình làm và cách sửa** 

## **4.3 Lỗi liên đến xuất URDF quan việc** 

## **4.3.1 Lỗi quan hệcấu trúc cây - tay máy** 

Hình 4.1: cây bịlỗi. 24 

## **Lỗi:** 

- Đây vốn là vịtrí của 3 khớp tay máy Arm1, Arm2, Ef. 

- Việc đểthiết kếcây như này sẽkhiến cho các khớp tay máy tưởng có liên kết với nhau sẽko có mối liên kết và không thểnào điều khiển được. 

## **Phương án sửa chữa:** 

- Điều chỉnh lại các mỗi quan hệgiữa Arm1, Arm2, Ef. 

- Gán mối quan hệParent - Child cho các link tay máy đểđảm báo chúng có liên kết với nhau đểcó thểđiều khiển vềsau. 

25 

Hình 4.2: Hình ảnh cây quan hệchuẩn sau khi đổi. 

26 

## **4.3.2 Lỗi quan hệcấu trúc cây - xích** 

Hình 4.3: Link components bịthừa. 

## **Lỗi:** 

- Việc gán bánh xích vào link components của base link sẽkhi cho mesh của vật thểbịlỗi và gây khó khăn cho việc tính toán quán tính. 

- Điều này sẽkhiến cho bánh xích mất đi tính chất vật lý cũng như khiến cho trục của xe có xu hướng chìm trực tiếp dưới z = 0. 

## **Phương án sửa chữa:** 

- Tạo 2 link riêng cho 2 bánh xe. 

27 

- Gán mối quan hệParent - Child cho các bánh xích đểđảm báo chúng có liên kết với base link đểcó thểđiều khiển vềsau. 

Hình 4.4: Hình ảnh cây quan hệchuẩn sau khi đổi. 

28 

## **4.4 Lỗi liên đến mô trên quan phỏng gazebo** 

- **4.4.1 Lỗi nổvật lý của agv cũng như không hiên agv khi nhét vô mô phỏng vật lý gazebo** 

   - Hình 4.5: Hình ảnh cây quan hệchuẩn sau khi đổi. 

   - **nhân:** 

   - • Do trong file Urdf đã thiếu đi các thông sốliên quan đến ma sát giữa mặt đất và bánh xe nên khiến cho xe bịrơi tựdo mất kiểm xoát . 

## **Nguyên nhân:** 

- Ngoài ra lý do mà xe không hiện là gazebo đã không thểnhúng trực tiếp vô file mesh (hay file STL cấu hình bềmặt ngoài của xe). 

Listing 4.1: code của bánh xe khi trước khi thêm các yếu tốvật lý cần thiết `<link name= "rw1_Link" > <inertial > <origin xyz= " -1.1102E-16 0 0" rpy= "0 0 0" /> <mass value= "0.3" /> <inertia ixx= "3E-04" ixy= "0" ixz= "0"` ~~a~~ `iyy= "3E-04"` 29 

```
iyz="0"
izz="3E-04"/>
</inertial >
<visual >
<origin
xyz="000"
rpy="000"/>
<geometry >
<mesh
filename="package: // view_robot_pkg /meshes/rw1_Link
.STL"/>
</geometry >
<material
name="">
<color
rgba="1111"/>
</material >
</visual >
<collision >
<origin
xyz="000"
rpy="000"/>
<geometry >
<cylinderradius="0.033"length="0.02"/>
</geometry >
</collision >
</link >
<joint
name="rw1"
type="continuous">
<origin
xyz=" -0.075-0.060.02"
rpy=" -1.570800"/>
<parent
link="base_link"/>
<child
link="rw1_Link"/>
<axis
```

30 

```
xyz="001"/>
</joint >
```

Listing 4.2: Terminal báo không tìm được mesh 

```
Err][MeshShape.cc :64]Failedtofindmeshfile[model
:// view_robot_pkg /meshes/base_link.STL]
[gzserver -1][Wrn][ FuelModelDatabase .cc :313]URInot
supportedbyFuel[model :// view_robot_pkg /meshes/
imu_Link.STL]
[gzserver -1][Wrn][SystemPaths.cc :459]Fileorpath
doesnotexist[""]
```

## **Phương án sửa chữa:** 

- đểxe không bịrơi thì phải gắn thêm các yếu tốvật lý cho từng bánh xe cũng như vẽcollision thành các hình khối đơn giản đểdễdàng cho việc tính toán vật lý trên gazebo. 

- Điều chỉnh lại code launch gazebo đểchúng có thểchỉtrực tiếp vô file mesh chứkhông phải thông qua file URDF. 

Listing 4.3: điều chỉnh collision cũng như là thêm thông sốvật lý 

```
<geometry >
<cylinderradius="0.033"length="0.02"/>
</geometry >
...
<gazeboreference="rw1_link">
<mu1>0.8</mu1>
<mu2>0.8</mu2>
<kp>1000000.0 </kp>
<kd>100.0 </kd>
<material >Gazebo/Black </material >
</gazebo >
```

**Code chỉđường dẫn trực tiếp vô file mesh trong file Launch** 

31 

`pkg_parent = os.path.dirname(pkg_share) set_gazebo_model_path = SetEnvironmentVariable( name='GAZEBO_MODEL_PATH', value=pkg_parent )` 

Hình 4.6: Xe Agv hiện sau khi sửa các lỗi. 

## **4.4.2 Lỗi lidar không nhận diện được vật thể** 

Hình 4.7: Xe Agv hiện sau khi sửa các lỗi. 

## **Nguyên nhân:** 

- Do code gốc trong file urdf đã khai báo sai tên của Link Lidar dẫn đến việc khi chạy mô phỏng, Rviz tuy vận nhận có lidar nhưng nó là lidar ảo mà không hềcó tín hiệu 

32 

Listing 4.4: Code lidar gốc 

```
<<gazeboreference="lidar">
<sensorname="lidar_sensor"type="ray">
<always_on >true </always_on >
<visualize >true </visualize >
<update_rate >10</update_rate >
<ray>
<scan >
<horizontal >
<samples >360</samples >
<resolution >1.0</resolution >
<min_angle > -3.14159 </min_angle >
<max_angle >3.14159 </max_angle >
</horizontal >
</scan >
<range >
<min>0.15 </min>
<max>8.0</max>
<resolution >0.015 </resolution >
</range >
<noise >
<type >gaussian </type >
<mean >0.0</mean >
<stddev >0.01 </stddev >
</noise >
</ray>
<pluginname="lidar_plugin"filename="
libgazebo_ros_ray_sensor .so">
<ros>
<remapping >~/ out:=scan </remapping >
</ros>
<output_type >sensor_msgs/LaserScan </output_type >
<frame_name >lidar </frame_name >
</plugin >
</sensor >
</gazebo >
```

**Phương án sửa chữa:** 

33 

- điều chỉnh lại code URDF cho phù hợp với cây quan hệcác thành phần. 

## **4.4.3 Lỗi lidar không nhận diện được vật thể** 

Hình 4.8: Xe Agv hiện sau khi sửa các lỗi. 

## **4.5 Thành sau như link phẩm cùng cũng github sản phẩm** 

- **Mã nguồn trên GitHub:** Click đểxem GitHub Repository 

- **vid thành phẩm (Google Drive):** Truy cập thư mục Google Drive 

34 

