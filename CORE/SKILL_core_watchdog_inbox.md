---
name: core_watchdog_inbox
system: CORE
description: "Use when: сторож loop_watch, loop_watch.lock, INBOX.md или персональный inbox_<ses_>.md, сигналы СТОП или КРАХ, дубли сторожей, квитирование ACK и архивирование INBOX."
when: loop_watch, loop_watch.lock, INBOX.md, inbox_, СТОП, КРАХ, крах, ложный крах, watchdog, сторож, дубль сторожа, INBOX_backup, sessions_registry, ACK
priority: critical
date: 24.12.2026
executor: Cline
---

# СТОРОЖ `loop_watch` И INBOX: ОДИН ХОЗЯИН, STOP ≠ КРАХ (v2.1 — тонкое ядро)

**Домен:** CORE (`D:\AI\repo\CORE\`).
**Единые дома правил (адреса и пороги здесь не дублируются):**
- Актуальные пути урны (`loop_watch.lock`, `sessions_registry.json`, `inbox_<ses_>.md`, `inbox_archive\`) и единый корень `D:\AI\tmp\log\` — `CORE\CULTURE_files.md` §1 (старый путь `D:\AI\log` ликвидирован 24.12.2026 без junction).
- Адрес сторожевого `INBOX.md` — `.clinerules` §КРАСНЫЕ ЛИНИИ «INBOX-КРАХ».
- Пороги зон окна, автоэстафеты и формат футера `[НОГА: …]` — `IDE\SKILL_ide_noga_health.md` §2.1.
- Скрытый запуск фонового процесса — `Python\SKILL_python_hidden_run.md`.

---

## 1. Единственный владелец `loop_watch.lock` и моно-писатель

- **Владелец lock:** файл `loop_watch.lock` в урне сторожа (`CORE\CULTURE_files.md` §1) хранит JSON `{"pid": <PID>, "started": "<дата>"}`. Единственный законный сторож — процесс с этим `PID` (а не самый старый или самый новый в списке).
- **Проверка и снятие дублей:**
  ```powershell
  Get-CimInstance Win32_Process -Filter "Name='python.exe' or Name='pythonw.exe'" |
    Where-Object CommandLine -like '*loop_watch*' |
    Select-Object ProcessId,CreationDate,CommandLine
  ```
  - Если владелец `lock` жив — **не останавливать его**; лишние дубли снять адресно `Stop-Process -Id <ЛИШНИЙ_PID> -Force`.
  - Если `PID` из `lock` мёртв — актуализировать замок или поднять один экземпляр по `Python\SKILL_python_hidden_run.md`. Два сторожа = дубли строк и ложные срабатывания.
- **Моно-писатель реестра и персональных inbox:**
  - Сторож — **единственный писатель** `sessions_registry.json` (атомарно через `tmp` + `os.replace`) и персональных файлов `inbox_<ses_>.md` (с авто-архивацией в `inbox_archive\` после закрытия сессии).
  - Нога читает **только свой** `inbox_<ses_>.md` и реестр (`OK_FROM_REGISTRY`); прямой SQL-запрос ноги в `kilo.db` запрещён (`mode=ro` — право только сторожа).
  - Общий `INBOX.md` (`.clinerules`) — только редкий производный `[VIEW]` (интервал задаётся конфигурацией сторожа).
- **Отсутствие реестра или `key_rule.json`:** нога сообщает статус `UNKNOWN` / `KEY_ABSENT` (футер с `approx` и `NO_COMMAND`), **не падает**; сторож работает по встроенным fallback-константам.

---

## 2. Разграничение `[СТОП]` ≠ `КРАХ` и квитирование `ACK`

- **`[СТОП]` — это порог окна, НЕ авария:** запись `[ОКНО N% | Задача: … | dir: … | СТОП]` означает приближение к лимиту контекста (`IDE\SKILL_ide_noga_health.md` §2.1). Агент при этом жив (`/status.up_agent=true`).
  - **Запрет:** при `[СТОП]` нельзя останавливать Агент, чистить БД или запускать «лечение краха». Сначала проверь `/status`, `PID`, `up_watchdog` и последние `ERROR` в `home_log`.
- **`КРАХ` — реальный сбой:** только отдельная строка `КРАХ — признак … Крах-скилл: …` требует разбора по указанному скиллу из `crash\`.
- **Квитирование `ACK` при сдаче эстафеты:** сторож снимает тревогу при записи `ESTAFETA_<ТЕМА>.md` **только** при наличии точного `session=<ses_>`, совпадающего с `sid` тревоги. Чужой `sid` даёт `AMBIGUOUS_ACK` (тревога остаётся), отсутствие `session=` — `KEY_ABSENT` + `NO_COMMAND`.

---

## 3. Архивация и очистка `INBOX.md` (без BOM)

1. **Проверить содержимое:** прочитать `INBOX.md` (`.clinerules`) в `UTF8` (учитывать, что при превышении порога байт сторож усекает файл — короткий `INBOX.md` не доказывает отсутствие краха, снимай копию сразу).
2. **Если внутри `КРАХ`:** **не очищать до разбора**; сохранить архив и отработать указанный крах-скилл.
3. **Если внутри только `[СТОП]` или служебные `[VIEW]`:** сначала скопировать в урну (`INBOX_backup_YYYY-MM-DD_HHMM.md` по адресу из `CORE\CULTURE_files.md` §1), затем очистить файл строго без UTF-8 BOM (`[IO.File]::WriteAllText(..., '', (New-Object Text.UTF8Encoding($false)))`).

---

## 4. Стоп-лист, Проба и Связи

- **Стоп-лист:** не убивать владельца `loop_watch.lock`; не лечить `[СТОП]` как `КРАХ`; не очищать `INBOX.md` без архивной копии; не делать прямой SQL в `kilo.db` из ноги; не трогать `Z:\`.
- **Проба:**
  1. Проверить через `Get-CimInstance`, что в системе работает ровно один процесс `loop_watch`, а его `ProcessId` совпадает с `pid` в `loop_watch.lock`.
  2. Проверить очистку `INBOX.md` без BOM → размер `0` байт, архивная копия лежит в урне.
- **Связи:** `CORE\CULTURE_files.md` (адреса урны, `sessions_registry.json` и `inbox_<ses_>.md`); `IDE\SKILL_ide_noga_health.md` (шкала зон окна и автоэстафета); `crash\SKILL_crash_constitution.md` (разбор реального `КРАХ`).
- **История:** `v1.0 (09.12.2026)` — регламент единого сторожа, `ACK` и очистки `INBOX`; `v2.1 (24.12.2026)` — перевод на «тонкое ядро», удаление отменённого плана junction и дублей цифр порогов/таймеров, привязка к `CULTURE_files.md` и `SKILL_ide_noga_health.md`.
