# -*- coding: utf-8 -*-
"""
实验十五 GUI编程（二） - 任务4
综合完成一个简易记事本、图片查看器或待办事项管理 GUI 程序。
本例实现待办事项管理：添加、完成标记、删除、保存到文件。
"""

import os
import tkinter as tk
from tkinter import messagebox

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
SAVE_PATH = os.path.join(DATA_DIR, "task15_待办事项.txt")


class TodoApp:
    """待办事项管理程序类"""

    def __init__(self, win):
        self.win = win
        self.win.title("待办事项管理")
        self.win.geometry("480x420")
        self.tasks = []
        self.build_ui()

    def build_ui(self):
        """搭建界面：输入框、列表、按钮"""
        tk.Label(self.win, text="待办事项管理", font=("微软雅黑", 15)).pack(pady=8)

        self.entry = tk.Entry(self.win, width=40)
        self.entry.pack(pady=5)

        self.listbox = tk.Listbox(self.win, height=12)
        self.listbox.pack(fill="both", expand=True, padx=10, pady=5)

        btn_frame = tk.Frame(self.win)
        btn_frame.pack(pady=8)
        tk.Button(btn_frame, text="添加", command=self.add).pack(side="left", padx=5)
        tk.Button(btn_frame, text="标记完成", command=self.finish).pack(side="left", padx=5)
        tk.Button(btn_frame, text="删除", command=self.delete).pack(side="left", padx=5)
        tk.Button(btn_frame, text="保存", command=self.save).pack(side="left", padx=5)

    def refresh(self):
        """刷新列表显示"""
        self.listbox.delete(0, "end")
        for task in self.tasks:
            self.listbox.insert("end", task)

    def add(self):
        """添加待办事项"""
        text = self.entry.get().strip()
        if not text:
            messagebox.showwarning("提示", "内容不能为空")
            return
        self.tasks.append(text)
        self.entry.delete(0, "end")
        self.refresh()
        print("添加：", text)

    def finish(self):
        """标记选中事项为已完成"""
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("提示", "请先选中一项")
            return
        idx = selected[0]
        if not self.tasks[idx].startswith("[完成]"):
            self.tasks[idx] = "[完成] " + self.tasks[idx]
            self.refresh()
            print("完成：", self.tasks[idx])

    def delete(self):
        """删除选中事项"""
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("提示", "请先选中一项")
            return
        removed = self.tasks.pop(selected[0])
        self.refresh()
        print("删除：", removed)

    def save(self):
        """保存待办事项到文件"""
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(SAVE_PATH, "w", encoding="utf-8") as f:
            for task in self.tasks:
                f.write(task + "\n")
        messagebox.showinfo("保存", f"已保存 {len(self.tasks)} 条待办事项")
        print("已保存到：", SAVE_PATH)


def main():
    """主函数：启动待办事项管理程序"""
    print("===== 待办事项管理 =====")
    win = tk.Tk()
    TodoApp(win)
    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
