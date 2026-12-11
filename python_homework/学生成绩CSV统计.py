# -*- coding: utf-8 -*-
"""
实验十二 文件操作（二） - 任务5
综合完成一个"学生成绩 CSV 读写与统计"程序。
功能：写入成绩表 → 读取 → 统计各科平均分 → 按总分排名 → 输出报告。
"""

import csv
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "task12_5_学生成绩.csv")
SUBJECTS = ["语文", "数学", "英语"]


def write_scores(path, students):
    """把学生成绩写入 CSV"""
    fieldnames = ["name"] + SUBJECTS
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)


def read_scores(path):
    """读取 CSV 返回字典列表"""
    with open(path, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def analyze(rows):
    """计算各科平均分并按总分排序，返回结果"""
    for row in rows:
        row["总分"] = sum(int(row[sub]) for sub in SUBJECTS)

    subject_avg = {}
    for sub in SUBJECTS:
        vals = [int(r[sub]) for r in rows]
        subject_avg[sub] = sum(vals) / len(vals)

    ranked = sorted(rows, key=lambda r: r["总分"], reverse=True)
    return subject_avg, ranked


def main():
    """主函数：综合 CSV 读写与统计流程"""
    print("===== 学生成绩 CSV 读写与统计 =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    data = [
        {"name": "张三", "语文": 85, "数学": 92, "英语": 78},
        {"name": "李四", "语文": 58, "数学": 66, "英语": 71},
        {"name": "王五", "语文": 92, "数学": 88, "英语": 95},
    ]
    write_scores(FILE_PATH, data)
    print(f"成绩表已写入：{os.path.basename(FILE_PATH)}")

    rows = read_scores(FILE_PATH)
    subject_avg, ranked = analyze(rows)

    print("\n--- 各科平均分 ---")
    for sub, avg in subject_avg.items():
        print(f"{sub}：{avg:.2f}")

    print("\n--- 按总分排名 ---")
    for i, row in enumerate(ranked, 1):
        print(f"第 {i} 名：{row['name']}，总分 {row['总分']}")


if __name__ == "__main__":
    main()
