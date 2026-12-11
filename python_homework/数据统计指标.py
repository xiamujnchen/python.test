# -*- coding: utf-8 -*-
"""
实验十六 数据分析、科学计算与可视化 - 任务3
计算数组或数据列的平均值、最大值、最小值、中位数等指标。
"""

import numpy as np


def describe(data):
    """计算一组数据的常用统计指标，返回字典"""
    arr = np.array(data, dtype=float)
    return {
        "平均值": np.mean(arr),
        "最大值": np.max(arr),
        "最小值": np.min(arr),
        "中位数": np.median(arr),
        "总和": np.sum(arr),
        "标准差": np.std(arr),
        "方差": np.var(arr),
    }


def main():
    """主函数：输出统计指标"""
    print("===== 数据统计指标 =====")

    scores = [85, 92, 78, 90, 66, 88, 95, 73, 81, 89]
    stats = describe(scores)

    for name, value in stats.items():
        print(f"{name}：{value:.2f}")

    # 对比 NumPy 自带分位数
    arr = np.array(scores)
    print(f"\n25% 分位数：{np.percentile(arr, 25):.2f}")
    print(f"75% 分位数：{np.percentile(arr, 75):.2f}")


if __name__ == "__main__":
    main()
