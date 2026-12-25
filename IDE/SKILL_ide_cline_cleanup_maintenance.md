---
name: ide_cline_cleanup_maintenance
system: CLINE
description: Схема хранения истории Cline и безопасная ротация/очистка по окну N дней. Папки sessions\<id>\, SQLite-индекс db\sessions.db (+WAL), поисковый индекс db\session-search.db, логи. Протокол: закрыть Code.exe/Cline.exe, проверить блокировку БД, бэкап, синхронное удаление папок + строк + VACUUM.
when: чистка истории cline, ротация сессий cline, sessions.db, session-search.db, WAL, очистка .cline\data, clean_cline_20d.py, обслуживание cline, бэкап сессий, taskHistory
priority: high
date: 02.12.2026
executor: Cline
---

# ОБСЛУЖИВАНИЕ И ОЧИСТКА ИСТОРИИ CLINE

**Зачем:** держать `%USERPROFILE%\.cline\data\` под контролем — удалять старые сессии без потери целостности интерфейса Cline (чтобы не остались «битые» пустые карточки), с бэкапом и без повреждения индекса БД.

## 1. СХЕМА ХРАНЕНИЯ (ФАКТ, снято 02.12.2026, Cline 4.1.28)

Корень: `%USERPROFILE%\.cline\data\`

| Объект | Что это |
|---|---|
| `sessions\<id>\` | папки сессий. Внутри: `<id>.json` (метаданные), `<id>.messages.json` (история шагов), `<id>.compaction.json` (маркер сжатия, mtime = момент), файлы субагентов `agent_<uuid>.messages.json` |
| `db\sessions.db` | **SQLite-индекс сессий** (таблица `sessions`). Ключевые поля: `session_id`, `source` (`vscode`/`desktop`), `started_at`, `updated_at`, `messages_path` (= путь в `sessions\<id>\`). Есть WAL: `sessions.db-wal`, `sessions.db-shm` |
| `db\session-search.db` | отдельный **поисковый индекс** (был ~571 MB) — не путать с индексом карточек |
| `logs\hooks.jsonl`, `logs\hub-daemon.log` | логи (десятки–сотни MB) |
| `globalState.json` | настройки Cline. **Ключа `taskHistory` в нём НЕТ** (в 4.1.28 история индексируется через `sessions.db`, а не JSON-списком) |
| `workspaces\<hash>\workspaceState.json` | состояние воркспейса (тоже без `taskHistory`) |

**ВАЖНО:** `taskHistory`-списка в JSON нет. Синхронизировать при удалении нужно **таблицу `sessions` в `sessions.db`**, иначе удалённые папки дадут «битые» карточки в истории.

## 2. ПРОТОКОЛ БЕЗОПАСНОЙ РОТАЦИИ

Порядок строго такой:

1. **Закрыть Cline/VS Code.** Проверить отсутствие процессов `Code.exe`, `Code - Insiders.exe`, `Cline.exe`, `cursor.exe`, `windsurf.exe`, `VSCodium.exe` (иначе они держат WAL/блокировку).
2. **Проверить блокировку БД** — попытка `BEGIN EXCLUSIVE` по `sessions.db`; занято → СТОП без изменений.
3. **Бэкап** в `D:\AI\tmp\log\urn\cline\cline_state_backup\`: `sessions.db` **вместе с `-wal` и `-shm`** и `globalState.json`. *(исторический пример, файла может не быть)*
4. **Удалить** папки `sessions\<id>\` со `LastWriteTime` старее порога (окно N дней) и **в той же транзакции** удалить из таблицы `sessions` строки, чей `messages_path` указывает в удалённые папки.
5. **`VACUUM`** для сжатия файла БД.
6. **Отчёт:** сколько папок/строк удалено, сколько осталось, сколько MB освобождено.

**Инструмент:** `D:\AI\repo\IDE\scripts\clean_cline_20d.py` (окно по умолчанию 20 дней).
- Предпросмотр (ничего не меняет): `python "D:\AI\repo\IDE\scripts\clean_cline_20d.py"`
- Выполнить: `python "D:\AI\repo\IDE\scripts\clean_cline_20d.py" --apply`

Скрипт сам: проверяет процессы, берёт эксклюзивную блокировку, делает бэкап, удаляет папки+строки, выполняет `VACUUM`, пишет отчёт `D:\AI\tmp\log\urn\cline\clean_cline_20d_report.txt`. Порог = момент запуска, поэтому число старых папок может отличаться на 1 при пересечении границы окна. *(исторический пример, файла может не быть)*

## 3. ГРАБЛИ

- **Не удалять папки без чистки `sessions.db`** — получатся пустые карточки в истории.
- **Не трогать `session-search.db`** тем же способом — это отдельный поисковый индекс (иной схемой), а не индекс карточек.
- **WAL:** правка `sessions.db` при живом Cline уйдёт в `-wal` и даст рассинхрон — обязателен шаг 1.
- `logs\hooks.jsonl` и `hub-daemon.log` растут сами; это логи, а не история — чистить отдельно и осознанно.

## 4. СВЯЗАННЫЕ
- `IDE\SKILL_ide_cline_index.md` — карта направления.
- `IDE\SKILL_ide_cline_session_audit.md` — чтение истории сессии, `db\sessions.db` как быстрый индекс.
