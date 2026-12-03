---
name: python-hidden-run
system: Python
description: Use when: GUI/демон на pythonw, запуск через .bat, subprocess на Windows — висящие или мигающие чёрные окна консоли. Стандарт тихого запуска.
when: pythonw, bat, start, cmd.exe окно, мигает, консоль, CREATE_NO_WINDOW, RunAs, UAC, WindowStyle Hidden, subprocess.Popen, subprocess.run, netsh, taskkill
priority: critical
date: 03.12.2026
executor: Kilo
---
# СТАНДАРТ ТИХОГО ЗАПУСКА В WINDOWS (03.12.2026, живой — FENnotKVN)

> Закон не пересказан; это правило направления. Правка — `SKILL_edit_gotchas.md` §0.

## 1. .bat для GUI и демонов Python
- ЗАПРЕЩЁН запуск `python.exe` из .bat без `start ""` — окно висит и виден консольный хвост.
- ТОЛЬКО: `start "" pythonw.exe "%~dp0script.py" %*` и `exit /b` (без ожидания завершения).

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
