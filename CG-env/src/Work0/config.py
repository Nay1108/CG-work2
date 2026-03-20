# src/Work0/config.py
import math
import taichi as ti

# 窗口配置
WINDOW_WIDTH = 700
WINDOW_HEIGHT = 700
WINDOW_TITLE = "3D Transformation (Taichi)"

# 三角形顶点
TRIANGLE_VERTICES = [
    [2.0, 0.0, -2.0],
    [0.0, 2.0, -2.0],
    [-2.0, 0.0, -2.0]
]

# 三角形边颜色
LINE_COLORS = [0xFF0000, 0x00FF00, 0x0000FF]  # 红,绿,蓝

# 相机配置
INITIAL_EYE_POS = (0.0, 0.0, 5.0)

# 投影矩阵参数
INITIAL_EYE_FOV = 45.0
INITIAL_ASPECT_RATIO = 1.0  # 700/700 = 1.0
INITIAL_Z_NEAR = 0.1
INITIAL_Z_FAR = 50.0

# 旋转控制
ROTATION_SPEED = 10.0
KEY_A = 'a'
KEY_D = 'd'
KEY_ESC = ti.GUI.ESCAPE

# 数学常量
DEG_TO_RAD = math.pi / 180.0