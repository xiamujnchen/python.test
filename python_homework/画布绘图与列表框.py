# -*- coding: utf-8 -*-
"""
实验十五 GUI编程（二） - 任务3
使用 Canvas 绘制简单图形，或使用 Listbox 管理待办事项。
本例同时演示 Canvas 绘图与 Listbox 列表管理。
"""

import tkinter as tk


def main():
    """主函数：Canvas 绘图 + Listbox 列表"""
    print("===== 画布绘图与列表框 =====")

    win = tk.Tk()
    win.title("实验十五 - 画布与列表框")
    win.geometry("520x420")

    # Canvas 绘图
    canvas = tk.Canvas(win, width=500, height=180, bg="white")
    canvas.pack(pady=8)
    canvas.create_line(20, 20, 200, 20, fill="red", width=2)
    canvas.create_rectangle(20, 40, 120, 120, outline="blue", width=2)
    canvas.create_oval(150, 40, 250, 140, outline="green", width=2)
    canvas.create_text(360, 80, text="Canvas 绘图", fill="purple", font=("微软雅黑", 14))

    # Listbox 管理待办
    tk.Label(win, text="待办事项：").pack()
    listbox = tk.Listbox(win, height=8)
    listbox.pack(fill="x", padx=10, pady=5)

    entry = tk.Entry(win, width=35)
    entry.pack(pady=5)

    def add_item():
        """添加待办事项"""
        text = entry.get().strip()
        if text:
            listbox.insert("end", text)
            entry.delete(0, "end")
            print("已添加待办：", text)

    def del_item():
        """删除选中待办事项"""
        selected = listbox.curselection()
        if selected:
            item = listbox.get(selected[0])
            listbox.delete(selected[0])
            print("已删除待办：", item)

    tk.Button(win, text="添加", command=add_item).pack(side="left", padx=20, pady=8)
    tk.Button(win, text="删除选中", command=del_item).pack(side="left", pady=8)

    print("窗口已创建，关闭窗口后程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
