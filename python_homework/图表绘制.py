# -*- coding: utf-8 -*-
"""
实验十六 数据分析、科学计算与可视化 - 任务4
使用 Matplotlib 绘制折线图、柱状图或散点图，设置标题、坐标轴和图例。
无界面环境使用 Agg 后端保存为图片文件。
"""

import os
import matplotlib

# 无界面环境下用 Agg 后端，避免弹窗依赖
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 配置中文字体，避免图表中文标题显示为方框
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
OUT_DIR = os.path.join(DATA_DIR, "figures")


def plot_line(x, y, outpath):
    """绘制折线图：标题、坐标轴、图例"""
    plt.figure(figsize=(7, 4))
    plt.plot(x, y, marker="o", color="blue", label="月度销量")
    plt.title("年度月度销量折线图")
    plt.xlabel("月份")
    plt.ylabel("销量")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


def plot_bar(categories, values, outpath):
    """绘制柱状图"""
    plt.figure(figsize=(7, 4))
    plt.bar(categories, values, color=["red", "green", "blue", "orange"])
    plt.title("各产品销量柱状图")
    plt.xlabel("产品")
    plt.ylabel("销量")
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


def plot_scatter(x, y, outpath):
    """绘制散点图"""
    plt.figure(figsize=(7, 4))
    plt.scatter(x, y, color="purple", alpha=0.7)
    plt.title("身高体重散点图")
    plt.xlabel("身高(cm)")
    plt.ylabel("体重(kg)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(outpath)
    plt.close()


def main():
    """主函数：生成三种图表并保存"""
    print("===== 图表绘制 =====")
    os.makedirs(OUT_DIR, exist_ok=True)

    months = list(range(1, 13))
    sales = [120, 135, 150, 168, 190, 210, 230, 225, 200, 180, 160, 145]
    plot_line(months, sales, os.path.join(OUT_DIR, "折线图.png"))

    products = ["A", "B", "C", "D"]
    amounts = [320, 450, 280, 510]
    plot_bar(products, amounts, os.path.join(OUT_DIR, "柱状图.png"))

    heights = [155, 160, 165, 170, 175, 180, 185]
    weights = [48, 52, 58, 65, 70, 78, 85]
    plot_scatter(heights, weights, os.path.join(OUT_DIR, "散点图.png"))

    print("三张图表已保存到：", OUT_DIR)
    for name in os.listdir(OUT_DIR):
        if name.endswith(".png"):
            print("  -", name)


if __name__ == "__main__":
    main()
