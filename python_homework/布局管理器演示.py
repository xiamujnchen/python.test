# -*- coding: utf-8 -*-
"""
实验十四 GUI编程（一） - 任务2
使用 pack()、grid() 或 place() 完成简单布局。
三个 Frame 分别演示三种布局管理器。
"""

import tkinter as tk


def main():
    """主函数：分别演示三种布局"""
    print("===== 布局管理器演示 =====")

    win = tk.Tk()
    win.title("实验十四 - 布局管理器")
    win.geometry("360x360")

    # pack 布局：按方向依次排列
    f1 = tk.LabelFrame(win, text="pack 布局", padx=5, pady=5)
    tk.Label(f1, text="顶部").pack(side="top")
    tk.Label(f1, text="左").pack(side="left")
    tk.Label(f1, text="右").pack(side="right")
    f1.pack(fill="x", padx=10, pady=5)

    # grid 布局：表格行列定位
    f2 = tk.LabelFrame(win, text="grid 布局", padx=5, pady=5)
    tk.Label(f2, text="用户名：").grid(row=0, column=0)
    tk.Entry(f2).grid(row=0, column=1)
    tk.Label(f2, text="密码：").grid(row=1, column=0)
    tk.Entry(f2, show="*").grid(row=1, column=1)
    f2.pack(fill="x", padx=10, pady=5)

    # place 布局：绝对坐标定位
    f3 = tk.LabelFrame(win, text="place 布局", width=330, height=90)
    tk.Button(f3, text="左下").place(x=10, y=30)
    tk.Button(f3, text="右下").place(x=230, y=30)
    f3.pack(padx=10, pady=5)

    print("三种布局已放置，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
