# -*- coding: utf-8 -*-
"""
实验十五 GUI编程（二） - 任务5
测试各按钮、菜单和异常输入，完善提示信息。
演示用 messagebox 对空输入、非法数字、非法选择给出友好提示。
"""

import tkinter as tk
from tkinter import messagebox


def validate_number(text):
    """校验输入是否为合法数字，返回 (是否合法, 数值或提示)"""
    if not text.strip():
        return False, "输入不能为空"
    try:
        return True, float(text)
    except ValueError:
        return False, "请输入合法的数字"


def main():
    """主函数：异常输入提示测试界面"""
    print("===== 异常输入提示测试 =====")

    win = tk.Tk()
    win.title("实验十五 - 异常输入提示")
    win.geometry("420x260")

    tk.Label(win, text="请输入一个数字：").pack(pady=8)
    entry = tk.Entry(win)
    entry.pack(pady=5)

    def on_submit():
        """回调：校验输入并给出对应提示"""
        ok, value = validate_number(entry.get())
        if ok:
            messagebox.showinfo("成功", f"输入合法，值为：{value}")
            print("合法输入：", value)
        else:
            messagebox.showerror("输入错误", value)
            print("非法输入：", value)

    def on_select():
        """回调：演示未选择时的提示"""
        choice = var.get()
        if choice == 0:
            messagebox.showwarning("提示", "请先选择一个选项")
        else:
            messagebox.showinfo("选择", f"你选择了选项 {choice}")

    tk.Button(win, text="提交", command=on_submit).pack(pady=5)

    var = tk.IntVar()
    tk.Radiobutton(win, text="选项1", variable=var, value=1).pack()
    tk.Radiobutton(win, text="选项2", variable=var, value=2).pack()
    tk.Button(win, text="确认选择", command=on_select).pack(pady=5)

    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
