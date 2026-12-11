# -*- coding: utf-8 -*-
"""
实验十四 GUI编程（一） - 任务1
建立主窗口，设置标题、大小，添加 Label、Button、Entry 组件。
演示 tkinter 窗口创建与三大基础组件。
"""

import tkinter as tk


def main():
    """主函数：创建窗口并放置基础组件"""
    print("===== 窗口与基本组件 =====")

    # 建立主窗口
    win = tk.Tk()
    win.title("实验十四 - 基础组件")
    win.geometry("400x300")

    # Label：标签
    label = tk.Label(win, text="欢迎学习 tkinter", font=("微软雅黑", 14))
    label.pack(pady=10)

    # Entry：单行输入框
    entry = tk.Entry(win, width=30)
    entry.pack(pady=5)

    # Button：按钮，点击后在控制台打印输入内容
    def on_click():
        print("输入框内容：", entry.get())

    button = tk.Button(win, text="点我", command=on_click)
    button.pack(pady=10)

    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()  # 进入事件循环


if __name__ == "__main__":
    main()
