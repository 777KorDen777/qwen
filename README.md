# Привет, мир! (Tkinter)

Небольшие приложения на **Python** с графическим интерфейсом (**Tkinter**):
- `hello_window.py` — открывает окно 300×200 с синей надписью **«Привет, мир!»** по центру.
- `sum_form.py` — форма для ввода двух чисел: после нажатия кнопки **«Ввод»** она исчезает,
  появляется надпись **«Привет, мир!»**, а под ней — результат сложения чисел.

## Структура проекта

```
qwen/
├── hello_window.py    # окно «Привет, мир!»
├── sum_form.py        # форма ввода чисел + сумма
├── run.sh             # скрипт автозапуска
├── requirements.txt   # зависимости (внешних пакетов нет)
├── venv/              # виртуальное окружение (создаётся автоматически, в Git не входит)
└── README.md          # этот файл
```

## Быстрый запуск (Ubuntu)

```bash
./run.sh
```

Скрипт сам:
1. проверит наличие Python;
2. создаст виртуальное окружение `venv/`, если его нет;
3. активирует его и установит зависимости из `requirements.txt`;
4. запустит `hello_window.py`.

## Ручной запуск (без скриптов)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python hello_window.py
```

Окно закрывается крестиком или `Ctrl+C` в терминале.

Запуск формы с суммой чисел:

```bash
./run.sh sum_form.py
```

## Если Tkinter не найден

Ошибка вида `ModuleNotFoundError: No module named '_tkinter'` или отсутствие `libtk8.6.so` означает, что не установлены системные библиотеки Tk. В Ubuntu достаточно:

```bash
sudo apt install python3-tk
```

## Полезные команды

```bash
source venv/bin/activate   # активировать окружение вручную
deactivate                 # выйти из окружения
git clone https://github.com/777KorDen777/qwen.git
```

## Требования

- Ubuntu
- Python 3.8+ (Tkinter входит в стандартную библиотеку)
- Внешние pip-зависимости отсутствуют
