#! /usr/bin/env python
# -*- coding: UTF-8 -*-
# 关节弧度的范围
GIMBAL_THETA_LOWERB = [-130,-60]#云台
GIMBAL_THETA_UPPERB = [130,90]
GIMBAL_THETA_CENTER = [0,0]

ARM_THETA_LOWERB = [-130,-60,-100,-100]#机械臂
ARM_THETA_UPPERB = [130,90,100,100]

MAX_SPEED = 200

CONTROL_T = 0.1
GIMBAL_CONTROL_T = 0.5

CLAW_ID = 4

# 抓取相关
if_catch = 0

catch_flag = 0
catch_cnt = 0
catch_max = 4
distance_min = 0.025

SERVO_PORT_NAME = '/dev/ttyUSB0'  # 舵机串口号
SERVO_BAUDRATE = 115200  # 舵机的波特率
SERVO_IDS = [0, 1, 2, 3]  # 云台的舵机的ID号列表
