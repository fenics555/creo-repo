---
name: prog_tool_template
system: Prog
description: Use when: создаётся или правится программа-инструмент дома — обязательный состав, канон папки, Закон №7 (четыре моста), автономность, приёмка.
when: новый инструмент, окно, ридми, кнопка ридми, лог, время работы, настройки, слои кнопок, версия в шапке, три руки, tool.json, portable_check, bridge_check, retention, автообновление
priority: critical
date: 25.12.2026
executor: Cline
---

# ШАБЛОН ИНСТРУМЕНТА ДОМА (обязательный состав) — V3 (25.12.2026)

Инструмент без любого пункта = **долг**, а не готовый. Закон №7 и API-блок — `CORE\SKILL_core_api.md`; адреса — `CORE\CULTURE_files.md` §1; гейты — `D:\AI\tools\AUDIT_PROGRAMM\README.md`.

## ОБЯЗАТЕЛЬНО у каждого нового инструмента
1. **Своё окно** (tkinter, дизайн Давыдовки) — пуск без агента.
2. **Свой лог** — `D:\AI\tmp\log\<имя>\<имя>.log`; операция одной строкой (дата · что · сколько).
3. **Время работы** — в окне («готово: N за X с») и в логе.
4. **README.md** (как пользоваться) + **кнопка «README»** на панели (выводит текст в окно).
5. **Настройки** — `settings\settings.json` (папка `settings\` РЯДОМ с инструментом, не в `data\`); переживают перезапуск, не в коде; **версионируются** (`settings_version` + миграции), старые — в `settings\backup_settings\`.
6. **Кнопки послойно:** слой 1 — настройки (папка/пороги/«Настройки…»/«README»); слой 2 — рабочие («Сканировать», «Выгрузить» …).
7. **Версия в шапке** — `V1..Vn` в ТРЁХ местах: заголовок окна, первая строка README, шапка кода.
8. **Три руки** — библиотека + CLI + окно; одна библиотека, один лок, один лог, один отчёт.

## Наследие и канон папки
Своя папка `D:\AI\tools\agent\<tool>\` переживает копирование на другой ПК:
```
tool.json            ← schema,id,class,engine,gui,settings,db,commands,inherits
<tool>.py            ← ДВИЖОК (CLI), код возврата 0/1/2
gui.py               ← ОКНО на ui_common (стандарт — Prog\SKILL_prog_windows_gui.md)
<tool>.bat/_gui.bat  ← входы: окно и CLI
settings\settings.json      ← локальные настройки + backup_settings\
db\<tool>.db         ← СВОЯ база (пишет только инструмент)
README.md ; log\
```
**Законы канона:** (1) нет папки — нет инструмента; (2) ни одного абсолютного пути в коде (`D:\`,`Z:\`) — только `__file__`/настройки/поиск; (3) пишет только в свою `db\`, общую БД агента читает; (4) настройки автономны: `default(tool.json) → общий(data\shared.json, только `inherits`) → локальный(settings\settings.json)`, локальный побеждает; (5) живой прогон вне агента и после переноса обязателен — `python D:\AI\tools\AUDIT_PROGRAMM\check\portable_check.py <папка>` → ПЕРЕНОСИТ/НЕ ПЕРЕНОСИТ; (6) API-мост для класса Р при `commands` в `tool.json` (`<tool>_api.py` + `<tool>_api_adapter.py` с `build_api()`; `prog_api_start`/`prog_bridge_matrix`).

## Закон №7 «Четыре Моста» (детали — `CORE\SKILL_core_api.md`)
Единый движок — одна правда. Сомневаешься «новый ли код» — считай НОВЫЙ (Ветка А).
- **Ветка А (создание):** функция выходит сразу со ВСЕМИ мостами — CLI (`<tool>.py <cmd>`/`__main__`), файловый API (хендлер в `_api_adapter.py` + `commands` в `tool.json`), HTTP (если есть сервер), UI (кнопка, класс Р), README (все мосты), smoke/тест (каждый мост). Готовность = все применимые мосты зелёные; «только окно»/«только CLI» — долг. Мок-smoke ≠ приёмка; сдача = Этап 7 (`Prog\SKILL_prog_automated_validation.md`).
- **Ветка Б (аудит):** `tool.json.commands` → сверить хендлеры `build_api().schema()`; CLI-движок запускается; HTTP-роут отвечает+CORS; UI `gui`/`gui_bat` зовут тот же движок; smoke покрывает каждый мост. Машинный аудит — `python D:\AI\tools\AUDIT_PROGRAMM\check\bridge_check.py [--program ID]` (RC 1 = долг). Release-гейт подключён в `make_version_json.py` и `pre-push`; матрица — `prog_bridge_matrix`.
- **Ветка В (функция внутри Агента, без отдельного tool.json):** CLI (`python -m <module>`), HTTP (`web\registry.py` + owner-модуль), UI (`ui\*`), tool (`<module>_tools.py`), README/smoke. Пример — `plm_nav_api.py` + `plm_nav_tools.py` + `web\routes_plm.py` + `ui\plm\*` + `dev\smoke_plm_nav.py`.

## Данные, приёмка, логи, бэкапы
- **База:** источник правды — локальная `<tool>\db\`; `agent.sqlite` — производный свод (агрегатор пересобирает, инструменты читают). Свои таблицы — с префиксом; чужое — только чтение.
- **Приёмка:** `py_compile` + `portable_check.py` ПЕРЕНОСИТ + `win_check` (окно) + строка в `PROGRAM_REGISTRY.md`. Без `portable_check` ПЕРЕНОСИТ = долг.
- **Логи** — `D:\AI\tmp\log\<имя>\`; отчёты — `D:\AI\tmp\log\reports\`; временное — своя урна (`CORE\CULTURE_files.md` §1).
- Перед записью — копия; пишущие режимы — флагом (`--apply`).
- **Бэкапы с retention (обязательно):** окно последних N (константа/настройка), сверх окна — удаляется (пример: `BACKUP_KEEP=3`; грабля: `db\backup\` без ротации дорос до 2 ГБ).
- **Автообновление (внешние пользователи):** версия — РОВНО ОДИН источник (`APP_VERSION`); манифест `version.json` (SHA256 по нормализованному `\r\n`→`\n`) через `make_version_json.py`; тянуть через GitHub API (`Accept: application/vnd.github.raw`, raw — резерв); установка = скачать→сверить SHA→снимок→заменить→лишнее в `obsolete\`; тест — только на КОПИИ; приёмка — живой `check_updates()` (`available=False`). Грабля — `crash\SKILL_crash_update-version-mismatch.md`, `crash\crash_update-test-self-overwrite.md`.
- **Тихий запуск** — `Python\SKILL_python_hidden_run.md` (`pythonw` + `CREATE_NO_WINDOW`; без слепого перезапуска, максимум 1 попытка/2 с).

## Автономность (02.10.2026)
1. Ни одного зашитого пути — только `settings\settings.json`. 2. Внешние программы искать по ПРИЗНАКУ (`Parametric\bin\parametric.exe`), не по имени папки; рекурсия узким корнем; самописные `.bat` владельца — не источник истины. 3. Логи/файлы — от места `.bat`. 4. Нет необязательной базы/файла — не поломка (строка в вывод + работа). 5. README перечисляет всё стороннее. 6. Проверка автономности — переносом папки и запуском. 7. Окно умеет показать найденное (кнопка «Пути»/`--show`).

## Блок «API» в README (шаблон — `CORE\SKILL_core_api.md` §5)
Есть API — раздел `## 🔌 API: УПРАВЛЕНИЕ БЕЗ СКРИПТОВ` (каркас, адаптер, команды, вкладка «API», `"apply": true` для write, пример `{"cmd":"status"}`). Нет API — `## 🔌 API` с явным «файлового `api\in|out` нет, только `.bat`+CLI».

## Вид шапки окна (образец)
`<Имя> V<n> — <назначение>   |   [слой 1: папка/пороги/Настройки/README]   |   [слой 2: рабочие кнопки]`

## Эталон V3 (`CORE\references\ETALON_V3.md`)
6 контрактов Эталона: **Hexagonal** (ядро без каналов, пути от `__file__`); **SSOT** (авто-скан `tool.json`=`schema()`); **конверт** (JSON-RPC: `{cmd,params,trace_id,idem_key}`→`{result|error,trace_id}`); **сервис** (`status/schema/settings/db_health`); **идемпотентность** (`idem_key`+`Lock`+`os.replace`); **Писарь** (`api\out` чистит лишь каркас).

## Связи
`CORE\SKILL_core_api.md` (Закон №7, API), `CORE\CULTURE_files.md` §1 (адреса), `D:\AI\tools\AUDIT_PROGRAMM\README.md` (гейты), `Prog\SKILL_prog_windows_gui.md` (окно), `Prog\SKILL_prog_automated_validation.md` (Этап 7), `Python\SKILL_python_hidden_run.md` (тихий запуск).
