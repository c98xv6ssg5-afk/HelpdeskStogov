import tkinter as tk
from View import LoginView
from Controllers.UserController import UserController
from tkinter import messagebox

def login_en(login, password):
    user = UserController.authenticate(login, password)


if __name__ == '__main__':
    root = tk.Tk()
    root.mainloop()
