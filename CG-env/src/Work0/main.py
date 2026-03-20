# src/Work0/main.py
import taichi as ti

# 初始化 Taichi
ti.init(arch=ti.gpu)

# 导入配置和物理模块
from .config import (
    WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE,
    INITIAL_EYE_POS, INITIAL_EYE_FOV, INITIAL_ASPECT_RATIO,
    INITIAL_Z_NEAR, INITIAL_Z_FAR,
    ROTATION_SPEED, LINE_COLORS, KEY_A, KEY_D, KEY_ESC
)
from .physics import vertices, screen_coords, compute_transform, init_triangle

def main():
    # 初始化三角形顶点
    init_triangle()
    
    # 打印顶点信息
    print("三角形顶点:")
    for i in range(3):
        print(f"  v{i}: {vertices[i]}")
    
    # 创建 GUI 窗口
    gui = ti.GUI(WINDOW_TITLE, res=(WINDOW_WIDTH, WINDOW_HEIGHT))
    
    angle = 0.0
    eye_pos = INITIAL_EYE_POS
    eye_fov = INITIAL_EYE_FOV
    aspect_ratio = INITIAL_ASPECT_RATIO
    zNear = INITIAL_Z_NEAR
    zFar = INITIAL_Z_FAR
    
    print("\n控制说明:")
    print("  A键 - 逆时针旋转 (+10°)")
    print("  D键 - 顺时针旋转 (-10°)")
    print("  ESC - 退出程序")
    
    while gui.running:
        # 处理键盘事件
        if gui.get_event(ti.GUI.PRESS):
            if gui.event.key == KEY_A:
                angle += ROTATION_SPEED
                print(f"逆时针旋转，当前角度: {angle:.1f}°")
            elif gui.event.key == KEY_D:
                angle -= ROTATION_SPEED
                print(f"顺时针旋转，当前角度: {angle:.1f}°")
            elif gui.event.key == KEY_ESC:
                gui.running = False
                print("程序退出")
        
        # 计算变换
        compute_transform(angle, eye_pos[0], eye_pos[1], eye_pos[2],
                         eye_fov, aspect_ratio, zNear, zFar)
        
        # 获取 2D 坐标并绘制
        a = screen_coords[0]
        b = screen_coords[1]
        c = screen_coords[2]
        
        gui.line(a, b, radius=2, color=LINE_COLORS[0])
        gui.line(b, c, radius=2, color=LINE_COLORS[1])
        gui.line(c, a, radius=2, color=LINE_COLORS[2])
        
        # 显示当前角度
        gui.text(f"Angle: {angle:.1f}°", pos=(0.01, 0.95), color=0xFFFFFF)
        
        gui.show()

if __name__ == "__main__":
    main()