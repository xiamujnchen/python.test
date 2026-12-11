# -*- coding: utf-8 -*-
"""
实验十二 文件操作（二） - 任务1
读写 CSV 文件，统计某列数据或按条件筛选记录。
演示 csv 模块的 DictReader / DictWriter 用法。
"""

import csv
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "task12_1_成绩表.csv")


def write_csv(path, rows, fieldnames):
    """写入 CSV 文件：fieldnames 指定表头，rows 为字典列表"""
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def read_and_stats(path, score_key="score"):
    """读取 CSV，统计记录数、平均分，并筛选及格记录"""
    with open(path, "r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))

    scores = [int(row[score_key]) for row in rows]
    total = len(scores)
    avg = sum(scores) / total if total else 0
    passed = [row for row in rows if int(row[score_key]) >= 60]
    return total, avg, passed


def main():
    """主函数：写 CSV → 读取统计 → 筛选及格"""
    print("===== 读写 CSV 并统计 =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    rows = [
        {"name": "张三", "score": 85},
        {"name": "李四", "score": 58},
        {"name": "王五", "score": 92},
        {"name": "赵六", "score": 76},
    ]
    write_csv(FILE_PATH, rows, ["name", "score"])

    total, avg, passed = read_and_stats(FILE_PATH)
    print(f"记录总数：{total}")
    print(f"平均分：{avg:.2f}")
    print(f"及格人数：{len(passed)}")
    print("及格名单：")
    for row in passed:
        print(f"  {row['name']} - {row['score']}")


if __name__ == "__main__":
    main()
