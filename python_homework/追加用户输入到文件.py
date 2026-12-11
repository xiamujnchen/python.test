# -*- coding: utf-8 -*-
"""
实验十一 文件操作（一） - 任务3
将用户输入追加到文件中。
演示追加模式 a：新内容写在文件末尾，不覆盖原有内容。
"""

import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "task3_追加用户输入.txt")


def append_line(path, text):
    """以追加模式 a 将一行文本写入文件末尾"""
    f = open(path, "a", encoding="utf-8")
    f.write(text + "\n")
    f.close()


def show_file(path):
    """显示文件当前全部内容"""
    if not os.path.exists(path):
        print("（文件尚不存在，内容为空）")
        return
    f = open(path, "r", encoding="utf-8")
    print("--- 当前文件内容 ---")
    print(f.read(), end="")
    f.close()


def main():
    """主函数：循环读取用户输入并追加，输入 q 结束"""
    print("===== 追加用户输入到文件 =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    while True:
        text = input("请输入要追加的内容（输入 q 结束）：")
        if text.strip().lower() == "q":
            break
        append_line(FILE_PATH, text)
        print("已追加。")

    show_file(FILE_PATH)
    print(f"\n文件已保存到：{FILE_PATH}")


if __name__ == "__main__":
    main()
