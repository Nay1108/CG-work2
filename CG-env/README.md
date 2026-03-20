## 实验日期：2026/3/19
## 实验人：王赛楠 202411998177

# 一、实验概述
## 1.实验目的
· 理解模型变换（Model Transformation）、视图变换（View Transformation）和投影变换（Projection Transformation）的基本原理
· 掌握三维空间中的齐次坐标表示和矩阵变换方法
· 实现将三维三角形通过MVP矩阵变换为二维屏幕坐标的过程
· 熟悉Taichi编程框架的并行计算特性
## 2.实验环境
· 编程语言：Python 3.12.13
· 核心框架：Taichi 1.6.0
· IDE：Trae
· 运行平台：Windows
# 二、项目架构
## 1.模块化结构
### config.py 参数配置 
集中管理所有可调参数，如窗口大小、颜色、相机参数等
### physics.py 数学计算 
实现MVP矩阵、坐标变换等GPU并行计算逻辑
### main.py 程序入口 
负责窗口创建、事件处理和图形渲染
# 三、实现功能展示
## 1.交互操作
· A键 - 逆时针旋转 (+10°)
· D键 - 顺时针旋转 (-10°)
· ESC - 退出程序
## 2.运行效果gif
![运行效果](https://github.com/Nay1108/CG-work2/blob/main/CG-env/1-ezgif.com-video-to-gif-converter.gif?raw=true)
