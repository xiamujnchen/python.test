# -*- coding: utf-8 -*-
"""
实验十四 GUI编程（一） - 任务5
观察并记录事件回调函数的执行过程。
演示鼠标点击、键盘按键、鼠标移动等事件的绑定与回调。
"""

import tkinter as tk


def main():
    """主函数：绑定多种事件并记录回调过程"""
    print("===== 事件回调过程观察 =====")

    win = tk.Tk()
    win.title("实验十四 - 事件回调")
    win.geometry("400x300")

    log = tk.Text(win, height=10, width=46)
    log.pack(pady=10)

    def record(event_name, detail=""):
        """向文本框记录一次回调事件"""
        log.insert("end", f"[回调] {event_name} {detail}\n")
        log.see("end")
        print(f"[回调] {event_name} {detail}")

    frame = tk.Frame(win, width=200, height=80, bg="lightblue")
    frame.pack(pady=5)
    frame.pack_propagate(False)

    def on_click(e):
        """鼠标左键点击回调"""
        record("鼠标点击", f"坐标=({e.x}, {e.y})")

    def on_key(e):
        """键盘按键回调"""
        record("键盘按下", f"按键={e.keysym}")

    def on_motion(e):
        """鼠标移动回调（只在按下左键移动时记录，避免刷屏）"""
        if e.state & 0x0100:
            record("鼠标拖动", f"坐标=({e.x}, {e.y})")

    frame.bind("<Button-1>", on_click)
    frame.bind("<B1-Motion>", on_motion)
    win.bind("<KeyPress>", on_key)

    tk.Label(win, text="点击蓝框 / 拖动 / 按任意键，观察回调记录").pack()

    print("窗口已创建，交互后关闭窗口程序结束。")
    win.mainloop()


if __name__ == "__main__":
    main()
