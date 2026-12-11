# -*- coding: utf-8 -*-
"""
实验十一 文件操作（一） - 任务4
复制一个文本文件，比较源文件与目标文件内容。
演示同时以读模式 r 和写模式 w 打开文件进行复制。
"""

import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SRC_PATH = os.path.join(DATA_DIR, "02_混合文本(1).txt")
DST_PATH = os.path.join(DATA_DIR, "task4_复制副本.txt")


def copy_file(src, dst):
    """复制源文件到目标文件，返回复制的字符数"""
    f_src = open(src, "r", encoding="utf-8")
    f_dst = open(dst, "w", encoding="utf-8")
    content = f_src.read()
    f_dst.write(content)
    f_src.close()
    f_dst.close()
    return len(content)


def compare_files(src, dst):
    """逐字节比较两个文件内容是否完全一致"""
    f_src = open(src, "r", encoding="utf-8")
    f_dst = open(dst, "r", encoding="utf-8")
    same = f_src.read() == f_dst.read()
    f_src.close()
    f_dst.close()
    return same


def main():
    """主函数：复制文件并比较内容"""
    print("===== 复制并比较文件 =====")
    if not os.path.exists(SRC_PATH):
        print(f"源文件不存在：{SRC_PATH}")
        return

    count = copy_file(SRC_PATH, DST_PATH)
    print(f"复制完成，共 {count} 个字符")
    print(f"源文件：{os.path.basename(SRC_PATH)}")
    print(f"目标文件：{os.path.basename(DST_PATH)}")

    if compare_files(SRC_PATH, DST_PATH):
        print("比较结果：两个文件内容完全一致 ✓")
    else:
        print("比较结果：两个文件内容不一致 ✗")


if __name__ == "__main__":
    main()
