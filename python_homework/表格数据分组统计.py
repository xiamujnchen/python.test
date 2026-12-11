# -*- coding: utf-8 -*-
"""
实验十六 数据分析、科学计算与可视化 - 任务2
使用 Pandas 读取 CSV 文件，查看前几行、选择列、处理缺失值并分组统计。
"""

import os
import pandas as pd

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
CSV_PATH = os.path.join(DATA_DIR, "task16_销售数据.csv")


def prepare_csv(path):
    """若数据文件不存在则生成一份含缺失值的示例销售数据"""
    if os.path.exists(path):
        return
    import csv

    rows = [
        {"地区": "华东", "产品": "A", "销售额": 100},
        {"地区": "华东", "产品": "B", "销售额": 150},
        {"地区": "华南", "产品": "A", "销售额": 200},
        {"地区": "华南", "产品": "B", "销售额": ""},
        {"地区": "华北", "产品": "A", "销售额": 120},
        {"地区": "华北", "产品": "B", "销售额": 180},
    ]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["地区", "产品", "销售额"])
        writer.writeheader()
        writer.writerows(rows)


def main():
    """主函数：Pandas 读 CSV → 查看 → 选列 → 处理缺失 → 分组统计"""
    print("===== 表格数据分组统计 =====")
    os.makedirs(DATA_DIR, exist_ok=True)
    prepare_csv(CSV_PATH)

    df = pd.read_csv(CSV_PATH)
    print("--- 前几行 ---")
    print(df.head())

    print("\n--- 选择'销售额'列 ---")
    print(df["销售额"])

    print("\n--- 缺失值统计 ---")
    print(df.isnull().sum())

    # 用均值填充缺失值
    df["销售额"] = df["销售额"].fillna(df["销售额"].mean())
    print("\n--- 填充缺失值后 ---")
    print(df)

    print("\n--- 按地区分组求和 ---")
    print(df.groupby("地区")["销售额"].sum())


if __name__ == "__main__":
    main()
