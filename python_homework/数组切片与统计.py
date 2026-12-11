# -*- coding: utf-8 -*-
"""
实验十六 数据分析、科学计算与可视化 - 任务1
创建 NumPy 一维/二维数组，完成切片、形状变换、广播和统计运算。
"""

import numpy as np


def main():
    """主函数：演示 ndarray 的创建、切片、变形、广播与统计"""
    print("===== 数组切片与统计 =====")

    # 一维数组
    a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    print("一维数组：", a)
    print("切片 a[2:6]：", a[2:6])
    print("步长切片 a[::2]：", a[::2])

    # 二维数组
    b = np.arange(12).reshape(3, 4)
    print("\n二维数组（3x4）：\n", b)
    print("取第 1 行：", b[1])
    print("取第 2 列：", b[:, 2])
    print("子矩阵 b[0:2, 1:3]：\n", b[0:2, 1:3])

    # 形状变换
    print("\nreshape 为 4x3：\n", b.reshape(4, 3))

    # 广播运算
    print("\n广播：二维数组 + 一维数组\n", b + np.array([10, 20, 30, 40]))

    # 统计运算
    print("\n--- 统计运算 ---")
    print("总和：", a.sum())
    print("均值：", a.mean())
    print("最大值：", a.max())
    print("最小值：", a.min())
    print("标准差：", round(a.std(), 2))


if __name__ == "__main__":
    main()
