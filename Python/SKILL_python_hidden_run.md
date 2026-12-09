---
name: python-hidden-run
system: Python
description: Use when: GUI/демон на pythonw, запуск через .bat, subprocess на Windows — висящие или мигающие чёрные окна консоли. Стандарт тихого запуска.
when: pythonw, bat, start, cmd.exe окно, мигает, консоль, CREATE_NO_WINDOW, RunAs, UAC, WindowStyle Hidden, subprocess.Popen, subprocess.run, netsh, taskkill
priority: critical
date: 09.12.2026
executor: Kilo
---
# СТАНДАРТ ТИХОГО ЗАПУСКА В WINDOWS (03.12.2026, живой — FENnotKVN)

> Закон не пересказан; это правило направления. Правка — `CORE\SKILL_core_edit_gotchas.md` §0.

## 1. .bat для GUI и демонов Python
- **ЖЁСТКИЙ ЗАПРЕТ (09.12.2026, владелец):** GUI-интерфейсы (`*_gui.bat`, лаунчеры программ,
  ярлыки) и фоновые демоны ЗАПРЕЩЕНО запускать консольным `python.exe` / `py.exe` без закрытия
  консоли — именно это даёт чёрные окна позади PLM Reader и подпрограмм.
- **ЕДИНЫЙ ШАБЛОН для всех GUI- и фоновых .bat:**
  `start "" pythonw.exe -X utf8 "%~dp0<script>.py" %*` + `exit /b` (без ожидания, без `timeout`).
- **CLI-диагностика и скрипты:** вывод перенаправлять в лог-файл и читать лог
  (`python.exe ... > "%~dp0log.txt" 2>&1`), а не открывать чёрное окно.
- **ЗАПРЕТ `cmd /c *.bat`**, если внутри батника есть `start ""` без `/B` и без `pythonw.exe` —
  такой вызов оставляет/плодит консольное окно.

## 2. UAC из .bat
- НЕ перезапускать сам .bat (плодит второе окно cmd.exe).
- ТОЛЬКО PowerShell напрямую `pythonw.exe`:
  `powershell -NoProfile -WindowStyle Hidden -Command "try { Start-Process 'pythonw.exe' -ArgumentList '<script>' -Verb RunAs -WindowStyle Hidden; exit 0 } catch { exit 1 }"`
- Отказ UAC (`catch`) — не закрываться с ошибкой, а продолжить в пользовательском режиме через `start "" pythonw.exe`.

## 3. Subprocess внутри Python
- ВСЕ `subprocess.Popen` / `subprocess.run` (netsh, taskkill, exe-движки) — только с
  `creationflags=subprocess.CREATE_NO_WINDOW`, иначе из `pythonw.exe` мигают чёрные окна.
- В коде — константа `CREATE = getattr(subprocess, "CREATE_NO_WINDOW", 0)`, передавать в каждый
  вызов, включая GUI-поток и `atexit`-блок.

## 4. Приёмка
- Открыть .bat двойным кликом: ни консольного окна, ни миганий при операциях.
- `Select-String`: `pythonw` + `start ""` в .bat; `CREATE_NO_WINDOW` в коде.
