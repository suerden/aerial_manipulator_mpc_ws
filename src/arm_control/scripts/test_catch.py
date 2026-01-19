#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
import rospy
from std_msgs.msg import Float64MultiArray
from sensor_msgs.msg import JointState
from sensor_msgs.msg import Imu,NavSatFix
from geometry_msgs.msg import PoseStamped, TwistStamped,PointStamped
from std_msgs.msg import Float64
from rosgraph_msgs.msg import Clock
import os
import sys
import time
import serial
import threading
import casadi as ca
import numpy as np
from scipy.spatial.transform import Rotation as R
import math

# 添加当前脚本所在目录到sys.path
current_dir = os.path.dirname(__file__)
utils_path = os.path.join(current_dir, "utils")
sys.path.append(utils_path)

from utils import ARM, config, common, UAV, MPC, UAV_ARM



def create_serial_port(port_name,SERVO_BAUDRATE=115200):
    try:
        # 尝试打开串口
        uart = serial.Serial(port=port_name, baudrate=SERVO_BAUDRATE,
                            parity=serial.PARITY_NONE, stopbits=1,
                            bytesize=8, timeout=0)  # 设置串口超时，避免阻塞
        print("成功打开串口")
        return uart
    except serial.SerialException as e:
        print("无法打开串口")
        return None


if __name__ == '__main__':
    # 参数配置

    IF_SIMULATION = rospy.get_param('/if_simulation', False)
    try:
        rospy.init_node('arm_control', anonymous=True)
        if not IF_SIMULATION:
            # 尝试创建串口
            uart = create_serial_port(config.SERVO_PORT_NAME)
            if uart is None:
                uart = create_serial_port('/dev/ttyUSB1')
        else:
            uart = None
        arm = ARM.ARM(uart=uart, SERVO_IDS=config.SERVO_IDS,if_simulation=IF_SIMULATION)
        uav = UAV.Myuav()
        uav_arm = UAV_ARM.UAV_ARM()

        if not IF_SIMULATION:
            arm_query_thread = threading.Thread(target=arm.keep_query_all_servos, daemon=True)
            arm_query_thread.start()
            print("查询舵机角度的线程已启动")
        pub_angular = rospy.Publisher('/le_arm_controller/command', Float64MultiArray, queue_size=10)
        time.sleep(0.5)

        while not rospy.is_shutdown():
            # 目标位置更新
            if config.if_catch == 0:
                print("！！！闭合！！！")
                arm.close_claw(config.CLAW_ID)   
                config.if_catch = 1  
            else:
                print("！！！打开！！！")
                arm.open_claw(config.CLAW_ID)
                config.if_catch = 0
            time.sleep(2)

    except rospy.ROSInterruptException:
        pass