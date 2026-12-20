---
name: core_home_log_and_diag
system: CORE
description: Use when: единый журнал home_log, многослойное логирование SYS/BRIDGE/PLM/LLM, err_kind, run_id, маскировка секретов, retention 5 дней, diag_report, сводный отчёт диагностики
when: home_log, JSONL, логи, журнал, SYS, BRIDGE, PLM, LLM, err_kind, run_id, secret mask, api_key, retention, home=5, diag_report, диагностика, /api/diag/logs, /api/diag/report, INBOX, atexit, write.lock
priority: high
date: 09.12.2026
executor: Кило
---

# HOME_LOG И DIAG_REPORT: МНОГОСЛОЙНЫЙ ЖУРНАЛ ДОМА

Факты 09.12.2026: `home_log.py` + `D:\AI\log\home\YYYY-MM-DD.jsonl`; `diag_report.py`;
`retention.json` `home=5`, cap 500 МБ. `Z:\` не трогать.

## 1. Слои и уровни

- Слои: `SYS` (ядро/порты/сторож), `BRIDGE` (HTTP/API/CLI/apply), `PLM` (сканер/БД/обмен),
  `LLM` (роутер/чат/ретраи).
- Уровни: `ERROR`, `WARN`, `ACTION` (запись/apply/scan), `INFO`.
- `err_kind` (единая классификация): `NET_TIMEOUT`, `DB_SQL`, `AUTH_PERM`, `CONTRACT`,
  `PARSE_IO`, `RUNTIME`, `OK`; отсутствующий в старых строках нормализуется при чтении.
- Обязательные поля строки: `ts`, `layer`, `level`, `program`, `event`, `msg`, `err_kind`,
  `run_id`, `pid`, `host`, `data`.

## 2. Надёжность

- Очередь + фоновый writer; **`atexit.register(_flush)` на уровне модуля**, не только CLI.
- `_flush` ждёт `unfinished_tasks`, а не `queue.empty()`; иначе последние события теряются.
- Ротация daily/50 МБ, `*.jsonl*` включая `.jsonl.1` в `stats/cleanup`.
- Межпроцессная блокировка `.write.lock` (msvcrt) вокруг append/rotate.
- `retention.json` читать **`utf-8-sig`**, писать **без BOM**; `home` clamp `1..365`.
- `home_cap_mb` — сервисный ключ `retention.json`, своей папки не имеет; `diag_report.lock` лежит
  в **корне** `D:\AI\log\`, а не в подпапке — обход/ротация должны видеть корень лога.
- Маскировать `Bearer`, `api_key=`, `apikey=`, `token=`, `access_token=`, `password=`, `secret=`,
  `key=` в `msg`, `path`, `data`; имя поля-секрета → `***`.
- `tail` фильтрует **до** отсечения лимита; `stats` без `tail(1000)` на каждый HTTP-запрос.

## 3. `run_id`

- HTTP: `http_handlers._home_begin` берёт `X-Run-Id` или создаёт новый.
- `core.post` вызывает `set_run_id(rid)` и пишет `LLM`.
- Фоновые потоки (`plm_nav_api` scan/worker): захватить `run_id` **до** `Thread.start()`,
  внутри потока `set_run_id(rid)` — ContextVar не наследуется автоматически.
- Один `run_id` должен связать строки SYS/BRIDGE/PLM/LLM одного запроса.

## 4. `diag_report.py`

- `python -m diag_report --run`; API `GET/POST /api/diag/report`; UI-кнопка.
- Проверяет порты 8765/11510/11434/8080, `loop_watch`, health, integrity `plm_reader.db`/`exchange.db`
  (`mode=ro`), `prog_bridge_matrix`, ERROR/WARN/`err_kind` за 24 ч, размер `home`.
- **Health без токена:** публичный `/status` (`up_agent/up_watchdog/up_router`), а не `/api/health`
  (он token и даёт 401).
- Отчёт: `D:\AI\log\reports\DIAG_YYYY-MM-DD_HHMM.md` + `.json`; статусы `OK/WARN/ERROR`.
- Автозапуск: 120 с после старта + раз в 24 ч, lock `D:\AI\log\diag_report.lock`.
- `home/2026-…jsonl` может содержать тестовые ERROR (`smoke_diag`) — отчёт честно покажет ERROR,
  это не сбой пульта.

## 5. API/UI

- `GET /api/diag/logs?layer=&level=&program=&err_kind=&run_id=&q=&limit=` (token).
- `GET /api/diag/report` (latest), `POST /api/diag/report` (запуск).
- UI «Логи / Диагностика»: фильтры, таблица + JSON-details, `log_keep_days` (5), сводный отчёт.
- CLI: `python -m home_log --emit/--tail/--stats/--set-keep-days`.

**Стоп-лист:** не писать секреты; не читать полный файл в `tail`; не удалять `home` без retention;
не считать `[СТОП]` крахом; `Z:\` не трогать.
