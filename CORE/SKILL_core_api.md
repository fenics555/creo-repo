---
name: core_api
system: дом
description: "Use when: всё про API дома — файловый API подпрограмм (api\\in|out без скриптов-обёрток), HTTP-роуты Агента, CLI-мост, турбо-поллинг, Закон Писаря, навигация API Creo. 🔴 ЗАКОН ПИСАРЯ: файлы API чистит сам каркас программы (ротор out, чистка in), а не клиент."
when: API, API дома, API подпрограммы, program_api, файловый API, управление без скриптов, api/in, api/out, вкладка API, schema, api_call, prog_bridge_call, prog_host, prog_bridge_matrix, cli_call, турбо, poll, писарь, ротор out, API Creo, creoson
priority: high
date: 25.12.2026
executor: Cline
---

# API ДОМА: АРХИТЕКТУРА И КОНТРАКТЫ (v2.3)

**Домен:** дом. Единые дома (не дублируются): Закон №7 «Четыре Моста» и класс Р — `Prog\SKILL_prog_tool_template.md`; адреса — `CORE\CULTURE_files.md`; реестр аудита/гейт мостов — `D:\AI\tools\AUDIT_PROGRAMM\README.md`; API Creo — `Creo\API\_INDEX.md`; эталон каркаса — `D:\AI\tools\agent\frame_reference.json`; план — `D:\AI\ЭСТАФЕТЫ\PLAN_AGENT_API.md`.

## 1. Суть, Закон автономного каркаса, мосты запуска
- **Механика:** клиент кладёт JSON в `api\in\<имя>.json` → программа исполняет своим движком → результат в `api\out\<имя>.json`.
- **🔴 Автономность:** каркас `<программа>_api.py` живёт **внутри папки программы** класса Р (перенос на другой ПК — копированием папки; общий модуль потерялся).
- **Мосты запуска:** `prog_api_start(program)` → headless `prog_host.py <id>` находит `*_api_adapter.py`, держит поток (`prog_api_state`/`prog_api_stop`); вызов в один шаг — `prog_bridge_call(program, cmd, params, start=1)`; матрица — `prog_bridge_matrix`. **Один исполнитель:** если окно (PID в `programs.json`) уже работает — `prog_host` не поднимается (API-поток в окне). Два поллера на одну `api\in` запрещены.

| Слой | Файл/адрес | Назначение |
|---|---|---|
| **Каркас** | `<программа>_api.py` (~9 КБ) | транспорт `in|out`, демон-поток, реестр команд, `schema`, журнал |
| **Адаптер** | `<программа>_api_adapter.py` | тонкая обвязка: `build_api()` регистрирует команды и зовёт движок |
| **Транспорт** | `api\in\*.json`, `api\out\*.json`, `api\out\_api_journal.log` | файловый обмен (в `.gitignore`) |
| **Окно (GUI)** | вкладка «API» | живой журнал команд/ответов |
| **Группы команд** | `A` жизнь (`ping/schema/status`), `B` настройки, `C` БД, `D` логи/окно, `E` операции | по `frame_reference.json` |

## 2. Закон Писаря и Турбо-режим (stdlib)
- **🔴 Закон Писаря (чистит тот, кто пишет):** чистоту `api\` держит **сам каркас**, не клиент:
  - `api\in\`: файл удаляется сразу после обработки (`_unlink`) + `_purge_stale_in(600)` (зависшие >10 мин).
  - `api\out\`: ротор `_rotate_out()` хранит `keep_out=200`; `_api_journal.log` не трогается.
- **⚡ Турбо-поллинг:** после команды пауза `0.02 с` (~22 мс), в простое растёт до `0.5 с` (не грузит CPU, чистая `stdlib` без `watchdog`); клиент `api_call` ждёт шагом `0.01 с`.

## 3. Безопасность, переносимость, грабли адаптеров
- **read/write:** `read=True` — свободно; write-команды (`read=False`) блокируются каркасом до движка без `"apply": true`.
- **БД/сеть:** `db_query` — только `SELECT`; общие базы — `?mode=ro` (ключ `dbs`); запись на `Z:\`/UNC запрещена.
- **Переносимость:** пути от `__file__`; для логов допустим `D:\AI\tmp\log\<имя>` с `fallback` на `<папка_программы>\log`.
- **Грабли (живые):**
  1. Сначала читай движок, потом адаптер (функция/класс? `OrphanScanner.scan()` → `None`, результат в `self.stats`).
  2. Внешний движок/библиотеки: `rules` (`..\rules_engine.py`, без settings); `batch_params` передаёт путь к `creo_read`, иначе `plan.py` падает.
  3. JSON настроек: сохраняй `indent`, `newline=''`, финальный `\n` (иначе ложный diff).
  4. Проба API: очисти `api\in|out` (иначе старый ответ), фикстура с разным содержимым, проверь отказ write без `apply`.
  5. Кольцевой импорт и SQLite: каркас не импортирует адаптер; при вложенных SQL — `.fetchall()` до следующего запроса.

## 4. HTTP-маршрутизация и CLI-мост Агента (UP-017.3 / UP-018)
- **Реестровые ручки (`web\registry.py`):** `POST /api/subprograms/<id>/run|apply` (admin, `gate()` до обработчика, обязательный `"apply": true`, честный `400` если каркас не объявлен, `body is not None` (UR-012)); `GET /api/subprograms/<id>/db` (`.sqlite`/`.db` в корне и `db\`, честный `404`).
- **CLI-мост (`ctl.py`):** data-команды только через `cli_call` и диспетчер `sub`; прямые `*_tools.py` запрещены (`up/down/status` — сервис портов/PID).
- **Новый HTTP-эндпоинт (4 слоя):** 1) `web\registry.py` — маршрут в `ROUTES_GET/POST/DELETE` (`public|token|admin`) + модуль-владелец; 2) resolver — wildcard `/api/<domain>/*`; 3) `http_handlers.py` — `do_GET/POST/DELETE`; 4) `web\routes_*.py` — обработчик возвращает `True`; `POST`-body нормализуется для `bytes`/`dict`.
- **Контракт `checks` (UP-014/UP-018):** callable-фиксы не в `GET /api/checks` (→ `TypeError`), наружу `fixable: bool`, вызов через `POST /api/checks/apply`; адаптер — pass-through (`{'ok': True, **res}`), сверка без volatile `secs`.

## 5. Единый блок «API» в README каждой программы класса Р
После вводного абзаца — один из блоков:
- **А (API есть):** `## 🔌 API: УПРАВЛЕНИЕ БЕЗ СКРИПТОВ` — каркас (`<tool>_api.py`), адаптер, число/список команд, вкладка «API», `"apply": true` для write, пример `{"cmd": "status"}`.
- **Б (API нет):** `## 🔌 API` — явно: файлового `api\in|out` нет, только `.bat` (GUI) и CLI.

## 6. Проба (без пробы задача не закрыта)
- Поднять мост без окна (`prog_api_start`/`build_api().start()`), очистить `api\in|out`, отправить `{"cmd": "schema"}` → список команд `< 100 мс`, `api\in` удалён каркасом.
- Write без `"apply": true` → отказ `ok: false` до движка.
- Гейты переносимости/мостов (`tool_contract.py`, `AUDIT_PROGRAMM\check\bridge_check.py`) → `0` ошибок.

## 7. Эталон V3 — шина и сервисы (детали — `CORE\references\ETALON_V3.md`)
- **Hexagonal:** ядро не знает канал; адаптер импортирует ядро, не наоборот; пути от `__file__`, fallback `data\`/`log\` рядом.
- **Discovery (SSOT):** реестр — авто-скан `tool.json` по `tools\`; `commands` (JSON Schema) = `schema()` адаптера.
- **Конверт (JSON-RPC 2.0 + trace):** запрос `{jsonrpc,id,cmd(=method),params,trace_id,idem_key}`; ответ `{jsonrpc,id,result|error{code,message,data},trace_id}` (result XOR error); `trace_id` от входа до `home_log`; `command/args` запрещены, `detail`=алиас `data`.
- **Сервис (IETF Health):** `status` (`pass|warn|fail`, `version`, `checks{db,storage,dependencies}`, `output`), `schema`, `settings_get/set`, `db_health`, `db_maintenance` — из любого канала.
- **Идемпотентность (Stripe):** «Ж» → `idem_key`; `in_flight/done/failed` под `threading.Lock`; повтор `done` = прежний `result`; `tmp+os.replace`.
- **Чистый Писарь:** клиент `api\out` НЕ удаляет; очередью владеет только каркас.

## 8. Связи и история
- **Связи:** `Prog\SKILL_prog_tool_template.md` (Закон №7 + класс Р); `Prog\SKILL_prog_python_fileexchange.md` (атомарный обмен); `Prog\SKILL_prog_windows_gui.md` (вкладка «API» в Tkinter); `Python\SKILL_python_hidden_run.md` (тихий запуск).
- **История:** v1.0 (30.11.2026) — свод API, Закон Писаря, турбо; v2.1 (24.12.2026) — тонкое ядро, вынос списка носителей, ссылки на `CULTURE_files.md`/`AUDIT_PROGRAMM`, контракты UP-014/UP-017.3/UP-018, грабли `rules`/`batch_params`; **v2.2 (24.12.2026) — сжатие ≤10 КБ**; **v2.3 (25.12.2026) — Эталон V3 (6 стандартов), детали — `CORE\references\ETALON_V3.md`**.
