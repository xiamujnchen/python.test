# -*- coding: utf-8 -*-
"""
实验十三 异常结构与程序调试、测试 - 任务4
使用 pdb 或 IDE 断点调试一个有逻辑错误的程序。
本脚本故意保留一个求平均的逻辑错误（把求和写成累加计数），
演示如何用 pdb 设置断点、单步执行、查看变量来定位问题。

调试方法：
    python -m pdb 断点调试演示.py
    在提示符后输入：
      b 18    # 在第18行设断点
      c       # 继续运行到断点
      p total # 查看变量 total
      n       # 单步执行
      q       # 退出调试
"""


def wrong_average(values):
    """【含逻辑错误】求平均值：错误地把 total 初始化后用 count 累加"""
    total = 0
    count = 0
    for v in values:
        total += count  # 错误：应为 total += v
        count += 1
    return total / len(values)


def right_average(values):
    """修正后的正确版本：累加每个元素值"""
    total = 0
    for v in values:
        total += v
    return total / len(values)


def main():
    """主函数：对比错误版本与正确版本的输出"""
    print("===== 断点调试演示 =====")
    data = [10, 20, 30, 40]

    wrong = wrong_average(data)
    right = right_average(data)

    print(f"错误版本结果：{wrong}  ← 用 pdb 调试定位")
    print(f"正确版本结果：{right}")
    print(f"正确平均值应为：{sum(data) / len(data)}")


if __name__ == "__main__":
    main()
