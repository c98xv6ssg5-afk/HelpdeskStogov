import tkinter as tk
from tkinter import ttk
from tkinter import filedialog

class CreateOfferView:
    def __init__(self, root, categories, on_submit, on_back):
        self.root = root
        self.root.title("Создание заявки")

        tk.Label(root, text="Тема").pack()
        self.name = tk.Entry(root)
        self.name.pack()

        tk.Label(root, text="Категория").pack()
        self.category = ttk.Combobox(root, values=categories)
        self.category.pack()

        tk.Label(root, text="Описание").pack()
        self.desc = tk.Entry(root)
        self.desc.pack()

        tk.Label(root, text="Прикрепление файла").pack()
        self.file_path = None
        tk.Button(
            root,
            text="Выбрать файл",
            command=lambda: self._choose_file(),
        ).pack()

        tk.Button(root, text="Отправить",
                  command=lambda: on_submit(
                      self.name.get(),
                      self.category.get(),
                      self.desc.get()
                  )).pack()

        tk.Button(root, text="На главную", command=on_back).pack()

    def _choose_file(self):
        # Путь сохраняем локально, но on_submit оставляем без изменения сигнатуры.
        self.file_path = filedialog.askopenfilename()