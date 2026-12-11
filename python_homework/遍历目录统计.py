# -*- coding: utf-8 -*-
"""
实验十二 文件操作（二） - 任务4
使用 os 或 pathlib 遍历指定目录，统计文件数量及扩展名分布。
演示 os.walk 与 pathlib.Path.rglob 两种遍历方式。
"""

import os
from collections import Counter
from pathlib import Path

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def stats_with_os(root):
    """用 os.walk 遍历目录，返回文件数与扩展名分布"""
    exts = Counter()
    count = 0
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            count += 1
            ext = os.path.splitext(name)[1] or "(无扩展名)"
            exts[ext] += 1
    return count, exts


def stats_with_pathlib(root):
    """用 pathlib 遍历目录，返回 .py 文件列表"""
    return [p.name for p in Path(root).rglob("*.py") if "__pycache__" not in str(p)]


def main():
    """主函数：统计作业目录的文件分布"""
    print("===== 遍历目录统计 =====")
    count, exts = stats_with_os(BASE_DIR)
    print(f"目录：{BASE_DIR}")
    print(f"文件总数：{count}")
    print("扩展名分布：")
    for ext, n in exts.most_common():
        print(f"  {ext}: {n}")

    py_files = stats_with_pathlib(BASE_DIR)
    print(f"\nPython 脚本数量：{len(py_files)}")
    print("部分文件名：")
    for name in py[:5] if (py := sorted(py_files)) else []:
        print(f"  {name}")


if __name__ == "__main__":
    main()
