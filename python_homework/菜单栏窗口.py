# -*- coding: utf-8 -*-
"""
实验十五 GUI编程（二） - 任务1
设计带菜单栏的窗口，实现打开、保存、退出等菜单命令。
演示 Menu 组件与 messagebox 提示。
"""

import tkinter as tk
from tkinter import messagebox


def main():
    """主函数：创建带菜单栏的窗口"""
    print("===== 菜单栏窗口 =====")

    win = tk.Tk()
    win.title("实验十五 - 菜单栏")
    win.geometry("500x350")

    text = tk.Text(win)
    text.pack(fill="both", expand=True)

    def new_file():
        """新建：清空文本区"""
        text.delete("1.0", "end")
        messagebox.showinfo("新建", "已新建空白文档")

    def open_file():
        """打开：弹出提示（完整实现见文件对话框演示.py）"""
        messagebox.showinfo("打开", "打开文件功能")

    def save_file():
        """保存：弹出提示"""
        messagebox.showinfo("保存", "文件已保存")

    def exit_app():
        """退出：确认后关闭窗口"""
        if messagebox.askokcancel("退出", "确定要退出吗？"):
            win.destroy()

    # 创建菜单栏
    menubar = tk.Menu(win)

    file_menu = tk.Menu(menubar, tearoff=0)
    file_menu.add_command(label="新建", command=new_file)
    file_menu.add_command(label="打开", command=open_file)
    file_menu.add_command(label="保存", command=save_file)
    file_menu.add_separator()
    file_menu.add_command(label="退出", command=exit_app)
    menubar.add_cascade(label="文件", menu=file_menu)

    edit_menu = tk.Menu(menubar, tearoff=0)
    edit_menu.add_command(label="复制", command=lambda: messagebox.showinfo("编辑", "复制"))
    edit_menu.add_command(label="粘贴", command=lambda: messagebox.showinfo("编辑", "粘贴"))
    menubar.add_cascade(label="编辑", menu=edit_menu)

    win.config(menu=menubar)
    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
