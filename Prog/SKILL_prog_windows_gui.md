---
name: prog_windows_gui
system: Prog
description: Use when: создаётся или правится Tkinter-окно программы дома — единый каркас ui_common, потоки, дизайн-константы, README/СТОП, таблицы и проверки
when: окно программы, gui.py, tkinter, ui_common, make_root, minsize, Thread, root.after, SettingsTable, result_tree, README, СТОП, дизайн окна, design_check, win_check
priority: critical
date: 09.12.2026
executor: Кило
---

# ОКНА ПРОГРАММ ДОМА — Tkinter-стандарт v16 (09.12.2026)

**Живой закон дома — `D:\AI\.clinerules`.** Этот скилл — рабочая выжимка фактического каркаса,
а не пересказ закона. Источник истины — код `D:\AI\tools\agent\ui_common.py` и окна на нём.
Исторические конспекты `repo\B&W` и `repo\ОКНА` перенесены в урну
`D:\AI\tmp\log\urn\repo_cleanup_2026-12-09\`; читать только при археологии.

## 1. Один каркас на все окна

Все рабочие окна программ используют `ui_common.py` (`import ui_common as U`). Своё окно без
каркаса — долг. Каркас даёт: заголовок с версией, `minsize`, тему, шапку, статусбар, журнал,
кнопку README, потоки, таблицу настроек, дерево результатов, сводку с процентом, редактор правил.

Запуск окна — только батником программы (`<prog>_gui.bat`), внутри `start "" pythonw.exe gui.py`.
Окно не запускает себя через `cmd /c` и не держит консоль.

## 2. Корень, шапка, раскладка

```python
import ui_common as U
from pathlib import Path

_HERE = Path(__file__).resolve().parent

class App:
    def __init__(self, root=None):
        self.root = root or U.make_root("V1 — ЧТО ДЕЛАЕТ ОКНО", "1020x620",
                                        minsize=(900, 560))
        U.head(self.root, "Человеческий заголовок",
               "Одна строка: что окно делает и где лежит результат.")
```

- `U.make_root(title, size, minsize)` ставит `title`, `geometry`, `minsize`, фон, `vista` (если есть),
  высоту строк Treeview. **`minsize` обязателен** — окно нельзя сжать в полоску.
- Заголовок: `V<версия> — <ЧТО ДЕЛАЕТ>`; версия видна пользователю.
- `U.split_result_left(root, right_width=430)` — результат слева, настройки/действия справа.
- `U.tabs(parent, ["Основное", "Форма", "Дополнительно"])` — вкладки по смыслу; редкое — в конце.
- Секции — `ttk.LabelFrame(text=" НАСТРОЙКИ ", padding=10)`, заголовок **в пробелах**.

## 3. Настройки — до сборки интерфейса

```python
st = U.load_settings("prog_name", defaults=my_defaults, tool_dir=_HERE)
root = U.make_root(...)
# поля уже получают значения из st
```

- `U.settings_path/load_settings/save_settings` — файл `settings\<имя>_settings.json`
  (или `data\<имя>_settings.json` для окон агента), битый JSON = `{}`, без падения.
- `U.mru_add/U.mru_list(name, tool_dir=...)` — недавние пути; используется в окнах с путями.
- `U.SettingsTable(parent, spec, log, on_apply)` — таблица
  `Опция | Значение | Статус | Описание`: `●` зелёная = изменено от умолчания, `○` = совпадает;
  двойной щелчок по Value, кнопки **«По умолчанию» / «Отменить изменения» / «Применить»**.
  `spec = [{"option": "...", "value": "...", "desc": "...", "default": "..."}]`.
- Секреты/ключи не писать в лог и не отдавать в отчёт.

## 4. Потоки — главный закон окна

**Долгая работа никогда не идёт в главном потоке.** Tk трогает только главный поток.

```python
def run(self):
    self.status.set("работаю…")
    U.run_in_thread(self.root, self.work, on_done=self.done,
                    on_error=lambda e: self.status.set("ошибка"),
                    log=self.log)

def work(self):
    # без Tk: файлы, subprocess, БД, сеть
    return result

def done(self, result):
    # уже в главном потоке через root.after(0/120, …)
    self.log("готово")
```

- `U.run_in_thread` кладёт результат в очередь и опрашивает `root.after(120, poll)`; UI не блокируется.
- Внешний процесс: `subprocess.Popen(..., creationflags=CREATE_NO_WINDOW)`, вывод — `queue.Queue`,
  насос перекладывает строки в лог через `root.after`.
- `U.stop_button(parent, log)` возвращает `(flag, button)`; длинные циклы читают `flag["flag"]`,
  процесс гасится `terminate()/kill()`. Кнопка СТОП обязательна там, где работа дольше секунды.
- Исключения — в `messagebox`/лог, не в консоль; сбой не роняет окно.
- В лог — код возврата и время: `=== код возврата: 0 за 3.3 с ===`.

## 5. Дизайн-константы (`ui_common.py`)

| Роль | Константа | Значение |
|---|---|---|
| фон окна | `U.BG` | `#f4f4f2` |
| основной текст | `U.FG` | `#1c1c1c` |
| подписи/пояснения | `U.MUTED` | `#5a5a5a` |
| главные кнопки | `U.ACCENT` | `#1f6fb2` |
| предупреждение/изменено | `U.WARN` | `#b8860b` |
| успех/изменено | `U.OK_C` | `#2e7d32` |
| ошибка/нарушение | `U.ERR_C` | `#c62828` |
| статусы дерева | `U.ICON_OK/ERR/WARN/SKIP` | ✅ ❌ ⚠️ ⊘ |
| статус настройки | `U.DOT_CHANGED/DOT_SAME` | ● ○ |

- Шрифт лога — `("Consolas", 9)`, фон `#101418` (каркас `log_view`).
- Шрифт заголовков — `("Segoe UI", 12, "bold")`, подписи — `("Segoe UI", 8)`.
- Внутри `ttk.LabelFrame` — только `ttk`; `tk.Label` — для цветных плашек-статусов.
- Никаких внешних GUI-библиотек: только `tkinter/ttk` из стандартной библиотеки.

## 6. Обязательные элементы окна

1. **README** — `U.readme_button(parent, _HERE, log)`: читает `README.md` программы в лог;
   при ошибке пишет «README не прочитан: …», не падает.
2. **СТОП** — `U.stop_button` у окон, запускающих процесс/долгий цикл.
3. **Плашка статуса** — `U.statusbar(root)` (`var.set(...)`), текст «готово / иду / ошибка».
4. **Журнал** — `U.log_view(parent, height=6)`, только чтение для пользователя.
5. **Действия** — `U.actions(parent, primary=(("ПРОВЕРИТЬ", fn),), secondary=(("Сохранить", fn),))`;
   главных кнопок две, остальные мельче.
6. **Результат** — `U.result_tree(parent, columns, titles, widths)` с тегами `fail/warn/ok`.
7. **Сводка** — `U.summary(parent)` → `(var, set_summary)`; `set_summary(total, ok, warn, label)`
   показывает числа и **процент соответствия** с полосой.
8. **Правила** — `U.RulesEditor` (текст IF…THEN…END_IF + форма + Up/Down), если окно правит правила.

## 7. Каркас окна — минимальный рабочий скелет

```python
class App:
    def __init__(self, root=None):
        self.root = root or U.make_root("V1 — ПРОВЕРКА", "1020x620", minsize=(900, 560))
        U.head(self.root, "Проверка", "Результат слева, настройки справа.")
        left, right = U.split_result_left(self.root, right_width=430)
        U.actions(left, primary=(("ПРОВЕРИТЬ", self.run),),
                  secondary=(("Сохранить", self.save),))
        self.tree = U.result_tree(left, ("icon", "id", "detail"),
                                  ("", "Пункт", "Что показала"), [30, 180, 360])
        self.sum_var, self.set_summary = U.summary(left)
        self._log_box, self._log_write = U.log_view(self.root, height=6)
        self.status = U.statusbar(self.root)
        U.readme_button(right, _HERE, self.log)

    def log(self, s):
        self._log_write(str(s))

    def run(self):
        self.status.set("иду…")
        U.run_in_thread(self.root, self.work, on_done=self.done, log=self.log)

    def work(self):
        return {"rows": [], "total": 0}

    def done(self, r):
        self.set_summary(r["total"], r["total"], 0)
        self.status.set("готово")
```

## 8. Модальные окна, отчёт, обратная связь

- Мелкие диалоги — единым стилем (заголовок, текст, одна кнопка «Закрыть»); не плодить разные размеры.
- Отчёт на диск пишет **движок**, окно показывает путь; имя — `REPORT_<тема>_<метка>.md` в `D:\AI\tmp\log\<prog>\`.
- Копирование в буфер — одна функция окна; запасной путь через Tk, без внешних утилит.
- Пояснение рядом с опасной кнопкой: «(старые версии — в бэкап, удаления нет)».

## 9. Приёмка окна

```powershell
python -m py_compile <prog>\gui.py   # строго workdir=<prog> (.clinerules §КРАСНЫЕ ЛИНИИ)
python dev\design_check.py      # 0 замечаний по окнам
python dev\ui_check.py          # если окно/витрина связаны с UI
```

- `design_check.py`: title с версией, `geometry`, `minsize`, README, потоки, отсутствие смешения tk/ttk.
- `checks.py` блоки `window_design` и `window_launch` держат стандарт в общем прогоне.
- Новое окно = папка программы + `gui.py` + `<prog>_gui.bat` + README + строки в `PROGRAM_REGISTRY.md`.

## 10. Анти-паттерны (не делать)

- Работа в главном потоке и `time.sleep` в обработчике кнопки.
- Обращение к Tk-виджетам из `threading.Thread` без `root.after`.
- Своё окно без `minsize` и без кнопки README.
- Логика движка внутри `gui.py` (окно зовёт движок, а не делает работу).
- Абсолютные пути в коде окна; настройки — только через файл.
- Смешение `tk.Label(bg=...)` внутри `ttk.LabelFrame` без нужды.
- `print()` вместо лога окна и `traceback` в консоль вместо `messagebox`.

## 11. Связь с API-мостом

Окно — одна из трёх рук программы. API-поток живёт в окне (или в headless-хосте `prog_host.py`
через `prog_api_start`); кнопки витрины не дублируют логику окна. API-команды и формат
`api\in|out` — `CORE\SKILL_core_api.md`; здесь только форма окна.
