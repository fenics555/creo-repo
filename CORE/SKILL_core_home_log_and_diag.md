---
name: core_home_log_and_diag
system: CORE
description: "Use when: единый журнал home_log, многослойное логирование SYS/BRIDGE/PLM/LLM, err_kind, run_id, маскировка секретов, retention и сводный отчёт диагностики diag_report."
when: home_log, JSONL, логи, журнал, SYS, BRIDGE, PLM, LLM, err_kind, run_id, secret mask, api_key, retention, diag_report, диагностика, /api/diag/logs, /api/diag/report, atexit, write.lock
priority: high
date: 24.12.2026
executor: Cline
---

# HOME_LOG И DIAG_REPORT: МНОГОСЛОЙНЫЙ ЖУРНАЛ ДОМА (v2.1 — тонкое ядро)

**Домен:** CORE (`D:\AI\repo\CORE\`).
**Единые дома правил (адреса и константы здесь не дублируются):**
- Актуальные пути каталогов логов, отчётов (`DIAG_*.md`), `retention.json` и сроки хранения — `CORE\CULTURE_files.md` §1 (единый корень `D:\AI\tmp\log\`).
- Правила `Z:\` и секретов — `.clinerules` §0, §4.2.

---

## 1. Архитектура, слои и уровни `home_log.py`

- **4 слоя:** `SYS` (ядро, порты, сторож), `BRIDGE` (HTTP, API, CLI, `apply`), `PLM` (сканер, БД, обмен), `LLM` (роутер, чат, ретраи).
- **4 уровня:** `ERROR`, `WARN`, `ACTION` (запись, `apply`, `scan`), `INFO`.
- **Единая классификация `err_kind`:** `NET_TIMEOUT`, `DB_SQL`, `AUTH_PERM`, `CONTRACT`, `PARSE_IO`, `RUNTIME`, `OK` (отсутствующее в старых строках нормализуется при чтении).
- **Обязательные поля JSONL-строки:** `ts`, `layer`, `level`, `program`, `event`, `msg`, `err_kind`, `run_id`, `pid`, `host`, `data`.

---

## 2. Надёжность, блокировки и маскировка секретов

- **Очередь и сброс на диск:** фоновый поток-писатель + **`atexit.register(_flush)` на уровне модуля** (не только в CLI). Метод `_flush` ждёт `unfinished_tasks`, а не `queue.empty()`, иначе последние события теряются при выходе.
- **Ротация и межпроцессная блокировка:** ротация daily / 50 МБ (`*.jsonl*`, включая `.jsonl.1` в `stats` и очистке); межпроцессный замок `.write.lock` (`msvcrt`) вокруг append/rotate.
- **Кодировка `retention.json`:** читать строго **`utf-8-sig`**, писать **без BOM**; параметр `home` ограничивать диапазоном `1..365`.
- **Сервисные ключи и замки в корне лога:** `home_cap_mb` — опциональный сервисный ключ `retention.json` (общий cap журнала `home` в МБ; при отсутствии работает дефолт `CAP_MB = 500` из `home_log.py`) и `diag_report.lock` находятся в корне каталога логов (`CORE\CULTURE_files.md` §1) — обход и ротация должны учитывать корень.
- **Маскировка секретов (обязательна):** вырезать/маскировать `Bearer`, `api_key=`, `apikey=`, `token=`, `access_token=`, `password=`, `secret=`, `key=` в `msg`, `path` и `data`; значение поля с именем секрета заменять на `***`.
- **Производительность чтения:** `tail` фильтрует записи **до** отсечения лимита; `stats` не вызывает `tail(1000)` на каждый HTTP-запрос.
- **Глобальный перехват ошибок (`install_hooks()`):** `home_log.install_hooks()` ставит `sys.excepthook` + `threading.excepthook` — необработанные ошибки главного потока и фоновых потоков пишутся в журнал (`layer=SYS`, `level=ERROR`, `err_kind=RUNTIME`); `KeyboardInterrupt/SystemExit` пропускаются, вывод в `stderr` сохраняется (`sys.__excepthook__`/`threading.__excepthook__`).
- **Анти-рекурсия хука:** под флагом `threading.local().busy`; исключение внутри самого `emit` глушится — рекурсии нет. Подключать в точках входа: `agent.py`, `prog_host.py`, `rules\gui.py`.

---

## 3. Сквозной `run_id` и фоновые потоки

- **HTTP:** `http_handlers._home_begin` берёт заголовок `X-Run-Id` или генерирует новый `run_id`.
- **LLM:** `core.post` вызывает `set_run_id(rid)` и пишет слой `LLM`.
- **Фоновые потоки:** `ContextVar` не наследуется автоматически — перед `Thread.start()` захватить текущий `run_id`, а внутри потока вызвать `set_run_id(rid)`, чтобы связать строки `SYS / BRIDGE / PLM / LLM` одного запроса.

---

## 4. Диагностика `diag_report.py` и API/UI

- **Запуск:** CLI `python -m diag_report --run`; HTTP `GET/POST /api/diag/report`; кнопка в UI. Периодический автозапуск после старта стека — по интервалу в настройках/планировщике `diag_report` (под замком `diag_report.lock`).
- **Контур проверки:** порты Агента/роутера/Ollama/моста, процесс `loop_watch`, публичный `/status` (**без токена**; не использовать `/api/health`, так как он требует токен и отдаёт `401`), `PRAGMA integrity_check` для баз в режиме `?mode=ro`, `prog_bridge_matrix`, сводка `ERROR/WARN/err_kind` за 24 ч и объём каталога `home`.
- **Отчёт:** сохраняется в каталог отчётов дома (`CORE\CULTURE_files.md` §1) в паре `DIAG_YYYY-MM-DD_HHMM.md` + `.json` со статусами `OK / WARN / ERROR`. *(Примечание: тестовые `smoke_diag` пишут в журнал реальный `ERROR` — отчёт честно отображает его, это не сбой пульта.)*
- **Ручки и CLI:**
  - `GET /api/diag/logs?layer=&level=&program=&err_kind=&run_id=&q=&limit=` (token);
  - `GET /api/diag/report` (последний отчёт), `POST /api/diag/report` (новый прогон);
  - CLI: `python -m home_log --emit | --tail | --stats | --set-keep-days | --gate`.

---

## 5. Стоп-лист, Проба и Связи

- **Стоп-лист:** не писать секреты в JSONL; не читать весь файл целиком в `tail`; не удалять `home` мимо `retention`; не считать `[СТОП]` в `INBOX` крахом (`CORE\SKILL_core_watchdog_inbox.md`); не трогать `Z:\`.
- **Проба:**
  1. Записать тестовое событие с `token=secret123` через `home_log` → в JSONL попало `***`, событие сброшено на диск после завершения процесса.
  2. Выполнить `python -m diag_report --run` → созданы `.md` и `.json` отчёты в каталоге отчётов дома (`CORE\CULTURE_files.md` §1) без 401-ошибок на health.
- **Связи:** `CORE\CULTURE_files.md` (единые адреса логов и `retention.json`); `CORE\SKILL_core_watchdog_inbox.md` (разграничение `[СТОП]` и `КРАХ`); `Prog\SKILL_prog_automated_validation.md` §7 (приёмочный гейт `home_log --gate`).
- **История:** `v1.0 (09.12.2026)` — свод правил журнала и диагностики; `v2.1 (24.12.2026)` — перевод на «тонкое ядро», удаление старых путей `D:\AI\log\` и зашитых таймеров автозапуска, добавление разделов «Проба» и «Связи».
