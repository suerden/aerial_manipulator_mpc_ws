这是我的硕士毕设 还在完善中 运行环境是基于XTdrone改的 
后续会逐步完善该仓库并发布教程 请耐心等待
仿真流程(whole process simulation)：
roslaunch le_arm iris_arm.launch
等一会儿。。。(wait a minute)
roslaunch test_fly test_control.launch 
roslaunch arm_control control_arm_sim.launch 


https://github.com/user-attachments/assets/bf33e65b-7bbc-4128-be86-fd8371dae202



单独对机械臂仿真（manipulator_only simulation）：
roslaunch le_arm le_arm_gazebo.launch
roslaunch test_fly get_ball_pos.launch 
roslaunch arm_control control_arm_single.launch 

https://github.com/user-attachments/assets/21fffab5-29e6-470c-8b12-90161bf154fc

加入视觉定位后的机械臂抓取实验：
roslaunch camera cube_test.launch
roslaunch arm_control control_arm_real.launch 


https://github.com/user-attachments/assets/e1739764-6231-4341-97f8-b2a75a8ab893


https://github.com/user-attachments/assets/8ea1d1ab-a39c-4282-98de-b2b0c8c96728





单独控制飞机：
roslaunch px4 indoor1.launch
roslaunch test_fly test_control.launch 

单双目相机视觉识别：
roslaunch camera detect_test.launch
双目相机的识别+定位
roslaunch camera cube_test.launch


https://github.com/user-attachments/assets/760d6548-a7e7-4154-9051-2f512a567654




实物流程(目标点为gazebo提供的虚拟点)：
roslaunch arm_control real_test_condition.launch 
roslaunch arm_control control_arm_real.launch 

手眼标定
roslaunch camera cube_test.launch
roslaunch arm_control arm_vision_biaoding.launch 



