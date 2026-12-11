# -*- coding: utf-8 -*-
"""
实验十一 文件操作（一） - 任务5
使用 with 语句改写上述程序，观察文件自动关闭。
演示 with 上下文管理：离开代码块时文件自动关闭，无需手动 close()。
"""

import os

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
FILE_PATH = os.path.join(DATA_DIR, "task5_with自动关闭.txt")


def write_and_read(path):
    """用 with 写入再读取，演示 with 块结束后文件自动关闭"""
    with open(path, "w", encoding="utf-8") as f:
        f.write("第一行：使用 with 语句\n")
        f.write("第二行：离开代码块自动关闭\n")
        print(f"with 块内写完后，f.closed = {f.closed}")

    # 离开 with 代码块，文件已被自动关闭
    print(f"离开 with 块后，f.closed = {f.closed}")

    with open(path, "r", encoding="utf-8") as f:
        print("--- 读取内容 ---")
        print(f.read(), end="")
        print(f"\n读取的 with 块内，f.closed = {f.closed}")

    print(f"读取的 with 块结束后，f.closed = {f.closed}")


def append_with(path, text):
    """用 with 以追加模式写入一行"""
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    """主函数：演示 with 语句的自动关闭与追加写入"""
    print("===== 自动关闭文件演示 =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    write_and_read(FILE_PATH)

    append_with(FILE_PATH, "第三行：追加的内容")
    print("\n--- 追加后重新读取 ---")
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        print(f.read(), end="")

    print(f"\n\n文件已保存到：{FILE_PATH}")


if __name__ == "__main__":
    main()
