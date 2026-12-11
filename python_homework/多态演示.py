# -*- coding: utf-8 -*-
"""
实验十 面向对象程序设计 - 任务3
通过不同子类对象调用同名方法，观察多态表现。
不同图形子类都实现 area() 方法，同一函数接收不同对象得到不同结果。
"""

import math


class Shape:
    """图形基类"""

    def area(self):
        """计算面积（由子类实现）"""
        return 0

    def name(self):
        """返回图形名称"""
        return "图形"


class Circle(Shape):
    """圆形类"""

    def __init__(self, radius):
        """构造方法：保存半径"""
        self.radius = radius

    def area(self):
        """重写：计算圆形面积"""
        return math.pi * self.radius ** 2

    def name(self):
        """重写：返回圆形名称"""
        return f"圆形（半径 {self.radius}）"


class Rectangle(Shape):
    """矩形类"""

    def __init__(self, width, height):
        """构造方法：保存宽和高"""
        self.width = width
        self.height = height

    def area(self):
        """重写：计算矩形面积"""
        return self.width * self.height

    def name(self):
        """重写：返回矩形名称"""
        return f"矩形（{self.width}×{self.height}）"


class Triangle(Shape):
    """三角形类"""

    def __init__(self, base, height):
        """构造方法：保存底和高"""
        self.base = base
        self.height = height

    def area(self):
        """重写：计算三角形面积"""
        return self.base * self.height / 2

    def name(self):
        """重写：返回三角形名称"""
        return f"三角形（底 {self.base}，高 {self.height}）"


def print_area(shape):
    """多态核心：同一函数接收不同子类对象，调用同名方法得到不同结果"""
    print(f"{shape.name()}：面积 = {shape.area():.2f}")


def main():
    """主函数：演示多态表现"""
    print("===== 多态演示 =====")
    shapes = [Circle(5), Rectangle(4, 6), Triangle(3, 8)]

    for shape in shapes:
        # 同样调用 print_area()，传入不同对象，表现不同
        print_area(shape)


if __name__ == "__main__":
    main()
