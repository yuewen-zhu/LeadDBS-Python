"""界面复现 · Python 第 1 版：空窗口 + 一行标题。

对应 MATLAB 版 gui_demo_01.m：
    figure('Name', 'Welcome to LEAD-DBS', 'Color', [1 1 1], ...)
    uicontrol(fig, 'Style', 'text', 'String', 'Welcome to Lead-DBS', ...)

运行：
    python gui_demo_01.py
"""

import tkinter as tk


def build_window():
    root = tk.Tk()
    root.title("Welcome to LEAD-DBS")
    root.configure(bg="white")
    root.geometry("900x620")

    label = tk.Label(root, text="Welcome to Lead-DBS",
                     bg="white", fg="#737373",
                     font=("Arial", 14), anchor="w")
    label.place(x=40, y=30, width=320, height=30)

    return root


def gui_demo_01():
    build_window().mainloop()


if __name__ == "__main__":
    gui_demo_01()
