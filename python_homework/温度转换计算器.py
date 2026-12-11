# -*- coding: utf-8 -*-
"""
实验十四 GUI编程（一） - 任务4
编写简单温度转换或加法计算器 GUI 程序。
本例实现摄氏度与华氏度双向转换。
"""

import tkinter as tk


def c_to_f(c):
    """摄氏度转华氏度"""
    return c * 9 / 5 + 32


def f_to_c(f):
    """华氏度转摄氏度"""
    return (f - 32) * 5 / 9


def main():
    """主函数：温度转换计算器界面"""
    print("===== 温度转换计算器 =====")

    win = tk.Tk()
    win.title("实验十四 - 温度转换")
    win.geometry("360x260")

    tk.Label(win, text="温度转换器", font=("微软雅黑", 14)).pack(pady=10)

    tk.Label(win, text="输入温度值：").pack()
    entry = tk.Entry(win)
    entry.pack(pady=5)

    result = tk.Label(win, text="结果将显示在这里", fg="green")
    result.pack(pady=10)

    def do_c_to_f():
        """回调：摄氏转华氏"""
        try:
            c = float(entry.get())
            result.config(text=f"{c}°C = {c_to_f(c):.2f}°F")
        except ValueError:
            result.config(text="请输入有效数字")

    def do_f_to_c():
        """回调：华氏转摄氏"""
        try:
            f = float(entry.get())
            result.config(text=f"{f}°F = {f_to_c(f):.2f}°C")
        except ValueError:
            result.config(text="请输入有效数字")

    tk.Button(win, text="摄氏 → 华氏", command=do_c_to_f).pack(pady=3)
    tk.Button(win, text="华氏 → 摄氏", command=do_f_to_c).pack(pady=3)

    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
