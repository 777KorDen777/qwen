# -*- coding: utf-8 -*-
"""
Программа выводит надпись "Привет, мир!" в отдельном оконшке (Tkinter).

Запуск:
    python hello_window.py
"""

import tkinter as tk


def main():
    # Создаём главное окно
    window = tk.Tk()
    window.title("Привет, мир!")
    window.geometry("300x200")

    # Добавляем надпись в окно
    label = tk.Label(
        window,
        text="Привет, мир!",
        font=("Arial", 24),
        fg="blue",
    )
    label.pack(expand=True)  # размещаем по центру окна

    # Запускаем главный цикл обработки событий
    window.mainloop()


if __name__ == "__main__":
    main()
