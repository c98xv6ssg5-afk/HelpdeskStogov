import tkinter as tk
from tkinter import ttk


class AnalyticsView:
    def __init__(self, root, stats, on_logout):
        self.root = root
        self.root.title("Аналитика")

        tk.Label(root, text="Статистика").pack()

        for key, value in stats.items():
            tk.Label(root, text=f"{key}: {value}").pack()

        tk.Button(root, text="Выйти", command=on_logout).pack()
