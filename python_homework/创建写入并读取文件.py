# -*- coding: utf-8 -*-
"""
实验十一 文件操作（一） - 任务1
创建文本文件并写入若干行内容，再读取并输出。
演示 open() 的写入模式 w 与读取模式 r，以及传统的 close() 关闭方式。
"""

import os

# 数据文件路径：放在脚本同级的 data 目录下
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "task1_创建写入读取.txt")


def write_file(path, lines):
    """写入若干行内容到文本文件（w 模式会覆盖原文件）"""
    f = open(path, "w", encoding="utf-8")
    for line in lines:
        f.write(line + "\n")
    f.close()


def read_file(path):
    """逐行读取文本文件并输出"""
    f = open(path, "r", encoding="utf-8")
    for line in f:
        print(line, end="")
    f.close()


def main():
    """主函数：先写入，再读取输出"""
    print("===== 创建写入并读取文件 =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    lines = [
        "第一行：Python 文件操作实验",
        "第二行：写入模式 w",
        "第三行：读取模式 r",
    ]
    write_file(FILE_PATH, lines)

    print("--- 读取并输出文件内容 ---")
    read_file(FILE_PATH)
    print(f"\n文件已保存到：{FILE_PATH}")


if __name__ == "__main__":
    main()
