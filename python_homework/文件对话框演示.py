# -*- coding: utf-8 -*-
"""
实验十五 GUI编程（二） - 任务2
使用文件对话框选择文件并显示文件路径内容。
演示 filedialog.askopenfilename 与 askopenfilenames。
"""

import tkinter as tk
from tkinter import filedialog, messagebox


def read_preview(path):
    """读取文件前若干行作为预览"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            lines = [next(f).rstrip() for _ in range(5)]
        return "\n".join(lines)
    except (UnicodeDecodeError, OSError) as e:
        return f"（无法读取为文本：{e}）"


def main():
    """主函数：选择文件并显示路径和内容预览"""
    print("===== 文件对话框演示 =====")

    win = tk.Tk()
    win.title("实验十五 - 文件对话框")
    win.geometry("540x400")

    path_label = tk.Label(win, text="尚未选择文件", wraplength=500, fg="blue")
    path_label.pack(pady=8, fill="x")

    content = tk.Text(win, height=15)
    content.pack(fill="both", expand=True, padx=10, pady=5)

    def choose_file():
        """回调：打开文件对话框选文件"""
        path = filedialog.askopenfilename(
            title="选择文件",
            filetypes=[("文本文件", "*.txt *.csv *.py"), ("所有文件", "*.*")],
        )
        if not path:
            return
        path_label.config(text=f"文件路径：{path}")
        content.delete("1.0", "end")
        content.insert("end", read_preview(path))
        print("已选择文件：", path)

    tk.Button(win, text="选择文件", command=choose_file).pack(pady=8)

    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
