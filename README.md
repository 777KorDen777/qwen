# Привет, мир! (Tkinter)

Небольшое приложение на **Python** с графическим интерфейсом (**Tkinter**):
открывает окно 300×200 с синей надписью **«Привет, мир!»** по центру.

## Структура проекта

```
qwen/
├── hello_window.py    # основное приложение (окно Tkinter)
├── run.sh             # скрипт автозапуска для Linux/macOS
├── run.bat            # скрипт автозапуска для Windows
├── requirements.txt   # зависимости (внешних пакетов нет)
├── venv/              # виртуальное окружение (создаётся автоматически, в Git не входит)
└── README.md          # этот файл
```

## Быстрый запуск

### Linux / macOS (bash)

```bash
./run.sh
```

Скрипт сам:
1. проверит наличие Python;
2. создаст виртуальное окружение `venv/`, если его нет;
3. активирует его и установит зависимости из `requirements.txt`;
4. запустит `hello_window.py`.

### Windows

Двойной клик по **`run.bat`** — или в командной строке:

```bat
run.bat
```

Логика та же: создание и активация окружения, установка зависимостей, запуск окна.

## Ручной запуск (без скриптов)

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python hello_window.py
```

Окно закрывается крестиком или `Ctrl+C` в терминале.

## Если Tkinter не найден

Ошибка вида `ModuleNotFoundError: No module named '_tkinter'` или отсутствие `libtk8.6.so` означает, что не установлены системные библиотеки Tk:

| ОС | Команда установки |
|----|-------------------|
| Debian / Ubuntu | `sudo apt install python3-tk` |
| Fedora | `sudo dnf install python3-tkinter` |
| macOS (Homebrew) | `brew install python-tk@3.12` |
| Windows | переустановить Python с галочкой **tcl/tk and IDLE** |

## Полезные команды

```bash
source venv/bin/activate   # активировать окружение вручную
deactivate                 # выйти из окружения
git clone https://github.com/777KorDen777/qwen.git
```

## Требования

- Python 3.8+ (Tkinter входит в стандартную библиотеку)
- Внешние pip-зависимости отсутствуют
