# -*- coding: utf-8 -*-
"""
实验十四 GUI编程（一） - 任务3
为按钮绑定点击事件，读取输入框内容并显示到标签。
演示事件绑定与回调函数更新界面。
"""

import tkinter as tk


def main():
    """主函数：按钮点击后把输入内容显示到标签"""
    print("===== 按钮事件与输入框 =====")

    win = tk.Tk()
    win.title("实验十四 - 按钮事件")
    win.geometry("360x220")

    tk.Label(win, text="请输入一段文字：").pack(pady=8)
    entry = tk.Entry(win, width=35)
    entry.pack(pady=5)

    result = tk.Label(win, text="（等待输入）", fg="blue")
    result.pack(pady=8)

    def on_click():
        """回调：读取输入框并更新标签文本"""
        text = entry.get()
        if text:
            result.config(text=f"你输入的是：{text}")
        else:
            result.config(text="输入不能为空")

    tk.Button(win, text="显示", command=on_click).pack(pady=5)

    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
