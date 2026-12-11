# -*- coding: utf-8 -*-
"""
实验十六 数据分析、科学计算与可视化 - 任务5
综合完成一个数据分析小案例：读取数据、清洗、统计并可视化输出结论。
无界面环境使用 Agg 后端保存图片。
"""

import os
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 配置中文字体，避免图表中文标题显示为方框
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CSV_PATH = os.path.join(DATA_DIR, "task16_成绩分析.csv")
OUT_PATH = os.path.join(DATA_DIR, "figures", "成绩分布.png")


def prepare_csv(path):
    """若数据文件不存在则生成示例成绩数据"""
    if os.path.exists(path):
        return
    import csv

    rows = [
        {"姓名": "张三", "语文": 85, "数学": 92, "英语": 78},
        {"姓名": "李四", "语文": 58, "数学": 66, "英语": 71},
        {"姓名": "王五", "语文": 92, "数学": 88, "英语": 95},
        {"姓名": "赵六", "语文": 76, "数学": 81, "英语": ""},
        {"姓名": "钱七", "语文": 63, "数学": 70, "英语": 68},
    ]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["姓名", "语文", "数学", "英语"])
        writer.writeheader()
        writer.writerows(rows)


def main():
    """主函数：读取 → 清洗 → 统计 → 可视化 → 输出结论"""
    print("===== 数据分析可视化案例 =====")
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    prepare_csv(CSV_PATH)

    # 1. 读取数据
    df = pd.read_csv(CSV_PATH)
    print("--- 原始数据 ---")
    print(df)

    # 2. 清洗：缺失值用列均值填充
    subjects = ["语文", "数学", "英语"]
    df[subjects] = df[subjects].fillna(df[subjects].mean())
    print("\n--- 清洗后（缺失值已填充）---")
    print(df)

    # 3. 统计：每科平均分、每人总分
    df["总分"] = df[subjects].sum(axis=1)
    print("\n--- 各科平均分 ---")
    print(df[subjects].mean().round(2))
    print(f"\n平均分最高的科目：{df[subjects].mean().idxmax()}")
    print(f"总分最高：{df.loc[df['总分'].idxmax(), '姓名']}（{df['总分'].max():.0f}分）")

    # 4. 可视化：三科平均分柱状图
    means = df[subjects].mean()
    plt.figure(figsize=(7, 4))
    plt.bar(subjects, means.values, color=["red", "green", "blue"])
    plt.title("各科平均分对比")
    plt.ylabel("分数")
    for i, v in enumerate(means.values):
        plt.text(i, v + 1, f"{v:.1f}", ha="center")
    plt.tight_layout()
    plt.savefig(OUT_PATH)
    plt.close()
    print(f"\n图表已保存：{OUT_PATH}")
    print("\n结论：数据已完成清洗、统计与可视化。")


if __name__ == "__main__":
    main()
