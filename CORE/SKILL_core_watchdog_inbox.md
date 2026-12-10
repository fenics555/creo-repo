---
name: core_watchdog_inbox
system: CORE
description: Use when: сторож loop_watch, loop_watch.lock, INBOX.md, СТОП или КРАХ, ложный крах, дубли сторожей, архивирование и очистка INBOX
when: loop_watch, loop_watch.lock, INBOX.md, СТОП, КРАХ, крах, ложный крах, окно, контекст, watchdog, сторож, PID 14124, PID 8700, дубль сторожа, INBOX_backup
priority: critical
date: 09.12.2026
executor: Кило
---

# СТОРОЖ `loop_watch` И INBOX: ОДИН ХОЗЯИН, STOP ≠ КРАХ

Живой факт 09.12.2026: жили **два** `loop_watch` (PID 14124 с 09:02 и 8700 с 11:24),
`loop_watch.lock` принадлежал **8700**, а INBOX писал пары `[СТОП]`. Старый PID 14124 снят;
остался один владелец. Обратная ситуация (lock на 14124, живой 8700) — тот же класс дефекта.

## 1. Владелец lock — единственный сторож

- Lock: `D:\AI\log\urn\cline\loop_watch.lock` — JSON `{"pid": <PID>, "started": "<дата>"}`.
- Владелец = PID из lock, а **не** первый/старый найденный процесс.
- Проверка всех экземпляров:
  ```powershell
  Get-CimInstance Win32_Process -Filter "Name='python.exe' or Name='pythonw.exe'" |
    Where-Object CommandLine -like '*loop_watch*' |
    Select-Object ProcessId,CreationDate,CommandLine
  ```
- Если владелец lock жив — **его не останавливать**. Лишние PID (не владельца) снять после сверки
  `CommandLine` и `CreationDate`:
  ```powershell
  Stop-Process -Id <ЛИШНИЙ_PID> -Force
  ```
- Если lock указывает на мёртвый PID, а живой сторож ровно один — актуализировать lock/перезапустить
  сторож по стандарту `Python\SKILL_python_hidden_run.md`; не оставлять два.
- Один сторож = один поток STOP/КРАХ; два = дубли строк INBOX и ложное «два краха».

## 2. `[СТОП]` ≠ `КРАХ`

- `[СТОП]` — **порог окна/контекста** (в записи `[ОКНО N% | Задача: … | dir: … | СТОП]`).
  Это не падение: Агент может быть жив, `/status.up_agent=true`.
- `КРАХ` — отдельная строка `КРАХ — признак … Крах-скилл: …`; только она означает срабатывание
  крах-паттерна и указывает скилл для разбора.
- **Запрет:** при `[СТОП]` не останавливать Агент, не чистить БД, не запускать «лечение краха».
  Сначала `/status`, PID, `up_watchdog`, последние ERROR в `home_log`; только потом решение.
- Высокий процент окна — повод начать новое окно/сменить задачу, а не «крах».

## 3. `INBOX.md`: архив → очистка, не удаление

1. Проверить содержимое: `Get-Content D:\AI\INBOX.md -Encoding UTF8`.
   **Усечение:** сторож режет INBOX при >2048 байт — пустой/короткий INBOX **не доказывает** отсутствие краха; архив снимать сразу.
2. Если строки только `[СТОП]`/служебные — **архивировать**, не терять:
   ```powershell
   Copy-Item D:\AI\INBOX.md "D:\AI\log\urn\cline\INBOX_backup_YYYY-MM-DD_HHMM.md" -Force
   ```
3. Очистить без BOM:
   ```powershell
   [IO.File]::WriteAllText('D:\AI\INBOX.md','',(New-Object Text.UTF8Encoding($false)))
   ```
4. Если в INBOX есть `КРАХ` — **не чистить до разбора**; сохранить архив и открыть указанный
   крах-скилл; очистка — после устранения причины.

**Стоп-лист:** не убивать владельца lock; не считать `[СТОП]` крахом; не терять INBOX без архива;
не трогать `Z:\`.
