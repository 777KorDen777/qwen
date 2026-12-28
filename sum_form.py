# -*- coding: utf-8 -*-
"""
Форма для ввода двух чисел (Tkinter).

- На форме расположено поле(я) для ввода чисел и кнопка "Ввод".
- При нажатии кнопки "Ввод":
    * сама кнопка скрывается (закрывается),
    * появляется окно с надписью "Привет, мир!",
    * ниже надписи отображается результат сложения введённых чисел.

Запуск:
    python sum_form.py
"""

import tkinter as tk


def show_result(entry_a, entry_b, frame, window):
    """Убирает форму ввода и показывает 'Привет, мир!' + сумму чисел."""
    # Считаем введённые числа
    try:
        a = float(entry_a.get().replace(",", "."))
        b = float(entry_b.get().replace(",", "."))
    except ValueError:
        # Если введены не числа — показываем ошибку, кнопка остаётся
        tk.Label(
            frame,
            text="Ошибка: введите два числа",
            font=("Arial", 12),
            fg="red",
        ).pack(pady=5)
        return

    total = a + b

    # Закрываем (удаляем) все элементы формы: поля ввода, метки и кнопку
    for widget in frame.winfo_children():
        widget.destroy()

    # Новое окно с надписью "Привет, мир!"
    hello = tk.Label(
        frame,
        text="Привет, мир!",
        font=("Arial", 24),
        fg="blue",
    )
    hello.pack(pady=(10, 5))

    # Результат сложения под надписью
    result = tk.Label(
        frame,
        text=f"Результат сложения: {a:g} + {b:g} = {total:g}",
        font=("Arial", 14),
    )
    result.pack(pady=5)


def main():
    window = tk.Tk()
    window.title("Сложение чисел")
    window.geometry("350x250")

    frame = tk.Frame(window)
    frame.pack(expand=True, fill="both", padx=20, pady=20)

    # Метки и поля для ввода двух чисел
    lbl_a = tk.Label(frame, text="Первое число:", font=("Arial", 12))
    lbl_a.pack(anchor="w")
    entry_a = tk.Entry(frame, font=("Arial", 12), width=15)
    entry_a.pack(pady=(0, 10))

    lbl_b = tk.Label(frame, text="Второе число:", font=("Arial", 12))
    lbl_b.pack(anchor="w")
    entry_b = tk.Entry(frame, font=("Arial", 12), width=15)
    entry_b.pack(pady=(0, 15))

    # Кнопка "Ввод"
    btn = tk.Button(
        frame,
        text="Ввод",
        font=("Arial", 12),
        command=lambda: show_result(entry_a, entry_b, frame, window),
    )
    btn.pack()

    window.mainloop()


if __name__ == "__main__":
    main()
