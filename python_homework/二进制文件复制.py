# -*- coding: utf-8 -*-
"""
实验十二 文件操作（二） - 任务3
以二进制模式复制图片或其他二进制文件并验证大小。
演示 rb / wb 模式与 shutil.copyfile 两种复制方式。
"""

import os
import shutil

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SRC_PATH = os.path.join(DATA_DIR, "02_混合文本(1).txt")
DST_MANUAL = os.path.join(DATA_DIR, "task12_3_手动复制.bin")
DST_SHUTIL = os.path.join(DATA_DIR, "task12_3_快速复制.bin")


def copy_manual(src, dst, chunk=4096):
    """用 rb/wb 分块复制二进制文件，适合大文件"""
    with open(src, "rb") as f_src, open(dst, "wb") as f_dst:
        while True:
            data = f_src.read(chunk)
            if not data:
                break
            f_dst.write(data)


def main():
    """主函数：两种方式复制并比较文件大小"""
    print("===== 二进制文件复制 =====")
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(SRC_PATH):
        print(f"源文件不存在：{SRC_PATH}")
        return

    src_size = os.path.getsize(SRC_PATH)

    copy_manual(SRC_PATH, DST_MANUAL)
    shutil.copyfile(SRC_PATH, DST_SHUTIL)

    print(f"源文件大小：{src_size} 字节")
    print(f"手动复制大小：{os.path.getsize(DST_MANUAL)} 字节")
    print(f"shutil 复制大小：{os.path.getsize(DST_SHUTIL)} 字节")

    with open(SRC_PATH, "rb") as a, open(DST_MANUAL, "rb") as b:
        same = a.read() == b.read()
    print(f"内容一致性：{'完全一致 ✓' if same else '不一致 ✗'}")


if __name__ == "__main__":
    main()
