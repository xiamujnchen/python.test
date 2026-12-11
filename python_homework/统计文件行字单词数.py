# -*- coding: utf-8 -*-
"""
实验十一 文件操作（一） - 任务2
统计文本文件的行数、字符数和单词数。
演示 read() 一次性读取全文，以及按行统计的方法。
"""

import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "02_混合文本(1).txt")


def count_stats(path):
    """统计文件的行数、字符数和单词数，返回结果字典"""
    f = open(path, "r", encoding="utf-8")
    content = f.read()
    f.close()

    lines = content.splitlines()          # 按行切分
    chars = len(content)                  # 字符总数（含换行）
    words = len(content.split())          # 按空白切分统计单词数
    return {"lines": len(lines), "chars": chars, "words": words}


def main():
    """主函数：统计并输出文件的行数、字符数、单词数"""
    print("===== 统计文件行字单词数 =====")
    if not os.path.exists(FILE_PATH):
        print(f"文件不存在：{FILE_PATH}")
        return

    stats = count_stats(FILE_PATH)
    print(f"文件：{os.path.basename(FILE_PATH)}")
    print(f"行数：{stats['lines']}")
    print(f"字符数：{stats['chars']}")
    print(f"单词数：{stats['words']}")


if __name__ == "__main__":
    main()
