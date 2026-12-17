---
name: core_api
system: дом
description: Use when: всё про API дома — API-слой подпрограмм (управление без вспомогательных скриптов через файловые JSON-команды api\in|out) и навигация на API Creo. Точка входа темы «API». 🔴 ЗАКОН ПИСАРЯ: файлы API чистит сам каркас программы (ротор out, чистка in), а не клиент.
when: API, API дома, API подпрограммы, program_api, plm_api, config_audit_api, dup_scan_api, cmnm_scan_api, orphan_scan_api, hol_check_api, drawing_audit_api, log_clean_api, make_lst_api, purge_versions_api, navigator_api, rules_api, checks_api, excel_api, db_profile_api, services_live_api, batch_params_api, plan_run_api, postregen_clean_api, agent_api, файловый API, управление без скриптов, api/in api/out, вкладка API, schema команды, api-пульт инструмента, pult_api, каналы управления, проба API, _probe, чистота API, писарь, ротор out, мусор api, api_call, турбо, poll, скорость API, нагрузка диск, API Creo, creojs, pfc, jlink, otk, creoson
priority: high
date: 30.11.2026
executor: Cline
---

# API ДОМА (точка входа темы; управление подпрограммами без вспомогательных скриптов)

> 🔗 **Смежная тема — API Creo:** `D:\AI\repo\Creo\API\_INDEX.md` → `SKILL_creo_creojs_api.md` (Creo.JS / `pfc*`),
> `SKILL_creo_api_ecosystem.md` (OTK, JLINK, VB, Web.Link, CREOSON). Там — API **самого Creo** (`pfc*`);
> здесь — API **подпрограмм дома** (как программа управляет собой). Разные предметы, перекрёстные ссылки для быстрого поиска.
> Живые образцы (боевые):
> - `D:\AI\tools\agent\plm_reader\plm_api.py` + `plm_api_adapter.py` (V221, **21 команда**: жизнь/настройки/БД/логи/операции + write).
> - `D:\AI\tools\agent\config_audit\config_audit_api.py` + `config_audit_api_adapter.py` (V2, **8 команд** read-only: status/settings/vars/install/audit/audit_protk/report_list/log_tail) — второй носитель, класс Р.
> - `D:\AI\tools\agent\dup_scan\dup_scan_api.py` + `dup_scan_api_adapter.py` (v1, **6 команд**: status/settings_get/settings_set/run/log_list/log_tail; поиск read-only, перенос — `mode=move`+`apply`) — третий носитель, класс Р.
> - `D:\AI\tools\agent\cmnm_scan\cmnm_scan_api.py` + `cmnm_scan_api_adapter.py` (v1, **6 команд**: status/settings_get/settings_set/run/log_list/log_tail; сверка внутреннего имени CMNM с именем файла, read-only) — четвёртый носитель, класс Р.
> - `D:\AI\tools\agent\orphan_scan\orphan_scan_api.py` + `orphan_scan_api_adapter.py` (v1, **6 команд**: status/settings_get/settings_set/run/log_list/log_tail; поиск чертежей-сирот, read-only, читает базы агента) — пятый носитель, класс Р. **Особенность:** движок — КЛАСС `OrphanScanner`, `scan()` ничего не возвращает (результат в атрибутах `stats`/`orphans`).
> - `D:\AI\tools\agent\hol_check\hol_check_api.py` + `hol_check_api_adapter.py` (v1, **6 команд**: status/settings_get/settings_set/run/log_list/log_tail; проверка таблиц отверстий `.hol`, read-only) — шестой носитель, класс Р.
> - `D:\AI\tools\agent\drawing_audit\drawing_audit_api.py` + `drawing_audit_api_adapter.py` (v1, **6 команд**: status/settings_get/settings_set/run/log_list/log_tail; аудит PDF-чертежей, read-only, требует `pymupdf`) — седьмой носитель, класс Р.
> - `D:\AI\tools\agent\log_clean\log_clean_api.py` + `log_clean_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/scan/clean/log_list/log_tail; уборка логов: `scan` read, `clean` write+apply, корзина) — восьмой носитель, класс Р.
> - `D:\AI\tools\agent\make_lst\make_lst_api.py` + `make_lst_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/build/write/log_list/log_tail; сборка list.lst: `build` read, `write` write+apply+бэкап `_pre`) — девятый носитель, класс Р.
> - `D:\AI\tools\agent\purge_versions\purge_versions_api.py` + `purge_versions_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/preview/execute/log_list/log_tail; очистка версий: `preview` read, `execute` write+apply+перенос в backup_dir) — десятый носитель, класс Р.
> - `D:\AI\tools\agent\navigator\navigator_api.py` + `navigator_api_adapter.py` (v1, **9 команд**: status/settings_get/settings_set/find/find_words/bom/path/log_list/log_tail; навигация по базам: поиск/деталировка/пути, всё read-only) — одиннадцатый носитель, класс Р.
> - `D:\AI\tools\agent\rules\rules_api.py` + `rules_api_adapter.py` (v1, **9 команд**: status/settings_get/settings_set/rules_get/rules_stats/rules_text/rules_check/log_list/log_tail; правила дома read-only) — двенадцатый носитель, класс Р. **Особенность:** движок ВНЕ папки (`..\rules_engine.py`), адаптер грузит из родительской папки; у rules нет settings-файла.
> - `D:\AI\tools\agent\checks\checks_api.py` + `checks_api_adapter.py` (v1, **5 команд**: status/registry/run/log_list/log_tail; ЕДИНЫЙ ПРОГОН проверок дома, read-only) — тринадцатый носитель, класс Р. **Особенность:** движок В КОРНЕ агента (`..\checks.py`); нет settings. **Pass-through (UP-014):** адаптер делегирует движку `{'ok': True, **res}` (`checks_api_adapter.py:79`); критерий UP-018 — ключевой набор 9/9 + равенство стабильных значений, volatile `secs` исключён. Единый источник отчётного каталога — движок `checks.py:35` `REPORT_DIR`; обёртка `checks_tools.py` удалена; ответы — прямые `auth.json_response` (`auth.json(` = 0).
> - `D:\AI\tools\agent\excel\excel_api.py` + `excel_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/read/build/log_list/log_tail; XLSX: `read` read, `build` write+apply) — четырнадцатый носитель, класс Р.
> - `D:\AI\tools\agent\db_profile\db_profile_api.py` + `db_profile_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/profile/run/log_list/log_tail; профиль баз read-only) — пятнадцатый носитель, **класс B (нет окна → батник-сервер `db_profile_api.bat`)**.
> - `D:\AI\tools\agent\services_live\services_live_api.py` + `services_live_api_adapter.py` (v1, **6 команд**: status/settings_get/settings_set/check/log_list/log_tail; проверка портов read-only) — шестнадцатый носитель, **класс B (батник `services_live_api.bat`)**.
> - `D:\AI\tools\agent\batch_params\batch_params_api.py` + `batch_params_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/plan/apply/log_list/log_tail; `plan` read, `apply` write+Creo) — семнадцатый носитель, класс Ж. **Особенность:** адаптер даёт движку путь к `creo_read` (в `plm_reader`) — сам `plan.py` падает.
> - `D:\AI\tools\agent\plan_run\plan_run_api.py` + `plan_run_api_adapter.py` (v1, **6 команд**: status/validate/from_bp/run/log_list/log_tail; `validate`/`from_bp` read, `run` write+Creo) — восемнадцатый носитель, класс Ж.
> - `D:\AI\tools\agent\postregen_clean\postregen_clean_api.py` + `postregen_clean_api_adapter.py` (v1, **7 команд**: status/settings_get/settings_set/plan/apply/log_list/log_tail; `plan`/`apply` требуют Creoson при моделях) — девятнадцатый носитель, класс Ж.
> Эталон-первоисточник: `D:\AI\tools\agent_settings\checks\stand_gui_v2.py` (методы `_api_*`, строки ~2546–2760).
> Эталонный каркас темы UP-017 (факт 27/27): `D:\AI\tools\agent\frame_reference.json` (v1, 07.12.2026).
> Дорожная карта и эстафета темы: `D:\AI\ЭСТАФЕТЫ\PLAN_AGENT_API.md`, `ESTAFETA_AGENT_API.md`.

## СУТЬ (одной фразой)

**ИИ (или внешний вызов) кладёт JSON-команду в `api\in\<имя>.json` — программа исполняет её СВОИМ методом
(как кнопку) и кладёт ответ в `api\out\<имя>.json`. Никаких внешних скриптов-обёрток.**
Единственный исполнитель — сама программа (её окно/движок); API — лишь ещё один её «орган управления».

**🔴 ЗАКОН ПИСАРЯ (кратко):** *файлы API чистит тот, кто пишет, — САМ КАРКАС программы (ротор `out`, чистка
`in`), а не клиент.* Копия программы на любом диске/машине остаётся чистой сама, при любом клиенте.
Подробно — раздел «ЧИСТОТА ФАЙЛОВ API — ЗАКОН ПИСАРЯ» ниже.

**🔴 ЗАКОН ЧЕТЫРЁХ МОСТОВ (Закон №7 канона инструмента):** любая новая функция выходит сразу со всеми
применимыми мостами — один движок + CLI + Файловый API (`*_api_adapter.py::build_api()` + имя в
`tool.json` → `commands`) + HTTP (если у программы есть сервер) + UI + README + smoke-тест всех мостов.
Файловый API — ОДИН из четырёх мостов, а не единственный. Полный текст — `Prog\SKILL_prog_tool_template.md`
(Закон №7). Мягкая проверка — `tools\agent\tool_contract.py::problems()` (⚠️ warn в `checks.py`).

## КОГДА ПРИМЕНЯТЬ

- Нужно управлять подпрограммой (`D:\AI\tools\agent\<имя>\`) **без** агента-обёртки и **без** HTTP-портов.
- ИИ должен читать/менять **настройки, базу, логи, состояние окна** и запускать **операции** программы.
- Нужен **самодокументируемый** канал: команда `schema` отдаёт список всех команд с параметрами.

## КОГДА НЕ ПРИМЕНЯТЬ

- Программа — «тело агента» (`agent.py`, `loop.py`, `http_handlers.py`) → это не класс Р, API не нужен.
- Разовая правка одного файла → хватит `editor`/скрипта, API избыточен.
- Уже есть рабочий канал (агент-обёртка `*_tools.py` через `importlib`; HTTP-витрина порт 8765) —
  API **дополняет**, не заменяет (`ESTAFETA_AGENT_API.md` §4.8).

## АРХИТЕКТУРА (что где лежит)

| Слой | Файл | Роль |
|---|---|---|
| **Каркас** | `<программа>_api.py` (напр. `plm_api.py`, ~9 КБ) | транспорт `in\|out`, поток, реестр команд, `schema`, журнал |
| **Адаптер** | `<программа>_api_adapter.py` (~тонкий) | регистрирует команды программы; зовёт ЕЁ методы |
| **Транспорт** | `<программа>\api\in\` (\*.json), `api\out\` (\*.json), `api\out\_api_journal.log` | файловый обмен |
| **Окно** | вкладка «API» в GUI | живой журнал команд/ответов (кнопки «Обновить», «Открыть папку») |
| **Запуск** | в `run_gui()` перед `mainloop` | `_API_GLOBAL.server = build_api(); server.start()` (поток-демон) |

## 🔴 ЗАКОН ДОМА: каркас — СВОЙ у КАЖДОЙ программы

**НЕ выносить общий каркас в единый модуль** (решение владельца 28.11.2026, `ESTAFETA_AGENT_API.md` §4.9).
Причина: перенос программы на другой ПК = копия её папки; общий модуль вне папки **потеряется**.
Дублирование ~9 КБ — **осознанная плата** за самодостаточность (`PROGRAM_REGISTRY.md` §Паспорт класса Р, п.1,7).
Каждая новая подпрограмма получает **свою** копию каркаса + тонкий адаптер под неё.

## ГРУППЫ КОМАНД (шаблон покрытия)

| Группа | Что | Примеры |
|---|---|---|
| **A. Жизнь** | состояние, версия | `ping`, `schema`, `status` |
| **B. Настройки** | чтение/запись реестра настроек | `settings_get/spec` (read), `settings_set/reset` (write, бэкап `.pre_`) |
| **C. База** | статистика, SELECT, обслуживание | по эталону `frame_reference.json`: `db_info/stats/view/query` (read), `db_export/backup/doctor` (write) — 27/27, нога 16 |
| **D. Логи/окно** | журналы, снимок состояния | `log_list/log_tail`, `window_state` |
| **E. Операции** | запуск движка | `op_where/tree/changes/check` (read), `scan_start` (write, фоном) |

### Ручки реестра run/apply (UP-017.3, нога 12, код `web\registry.py:140–141,323–352`)

- POST `/api/subprograms/<id>/run|apply` — уровень admin, gate до обработчика; обработчик пишет JSON-команду в `api\in` программы (маска `*.json`), сам движки не исполняет; обязательный `apply: true` (`:338–339`); без каркаса — честный 400 «каркас api\ не объявлен» (`:342`); UR-012 `body is not None` — до обработчика (`:325–326`).
- Реестровая ручка `GET /api/subprograms/<id>/db` (`registry.py:308–317`): корень папки программы **и** подпапка `db\`, расширения `.sqlite`/`.db` (UP-017.16, применено ногой 16); честный 404 при отсутствии БД.

## БЕЗОПАСНОСТЬ (обязательные правила)

- **read** — свободно; **write** (`read=False`) — **только** с флагом `"apply": true` в JSON-команде.
- Настройки — **только** через реестр программы (напр. `plm_settings.SETTINGS_SPEC`), с **бэкапом** перед записью.
- База — **только** через модуль-владелец схемы (напр. `plm_database`); `db_query` — **только SELECT**.
- **Группы B/C по общим базам дома** — строгий ro (`uri=True` + `?mode=ro`); путь — только из settings, ключ `dbs` (именованные роли, UP-017.17); общие файлы — системный exception (план §1 п.4, зафиксирован ногой 16). skills_index — модель через штатный шлюз 11510 (ключ `gateway`, UP-017.15, хардкод 11434 снят).
- **`Z:` (шара) и UNC — только чтение.** Запись в сетевой путь запрещена (проверка `_is_writable`).
- Файлы Creo (`*.prt/.asm/.drw`) читает **только** штатный сканер (напр. `plm_scanner.py`), API их не парсит.
- API обёрнут в `try/except` — сбой API **не должен ронять окно** программы.
- Статусы отказов — честные (не 200): `gate()` до обработчика — 401 (`registry.py:148,153`), 403 не-admin (`:156`), 404 «нет в реестре», 400 UR-012; UI-слой статусы не переписывает (`app.js:50`).

## ПЕРЕНОСИМОСТЬ (миграция на другой ПК)

- Все пути — **относительно файла** (`os.path.dirname(os.path.abspath(__file__))`) → `api\` рядом с программой.
- Жёсткий путь дома разрешён **только для лога**: приём `os.path.join('D:', os.sep, 'AI', 'log', '<имя>')`
  с **fallback** `os.path.join(HERE, 'log')`, если `D:\AI\log` нет (как в `engine.py`, `plm_reader.py`).
- Проверка автономности: `python -c "import tool_contract as t; print(t.problems(r'<папка>'))"` → **ошибок быть не должно**.
- `portable_check.py` для больших программ (с базой) может таймаутить 30 с — запускать **фоном** с логом.

## КРАСНЫЕ ЛИНИИ (грабли темы)

- 🔴 **НЕ оптимизировать** дубликаты каркасов в общий модуль (см. «ЗАКОН ДОМА» выше).
- 🔴 **Кольцевой импорт:** каркас НЕ должен импортировать адаптер; адаптер импортирует каркас (`from plm_api import AgentApi`).
- 🔴 **`importlib` под другим именем** ломает внутренние `import` модуля → папку программы класть в `sys.path`.
- 🔴 **Вложенный `cur.execute` на одном курсоре** обрывает цикл → материализовать `.fetchall()` ДО вложенных запросов.
- 🔴 **Проверка версии в пробе:** при подъёме `APP_VERSION` обновить пробу (иначе ложный провал `status`).
  **Живой случай 30.11.2026:** поднял PLM `V221`→`V222` (правка `plm_api`), проба `_probe_api_all.py` ждала
  `version=='V221'` → провал `A.status`. Плюс старая проба PLM **не чистила `out`** перед стартом → читала
  старые ответы (провал смещался `A.status`→`A.ping`). Лечение: обновил ожидаемую версию + добавил `clean_api()`.
  **Правило:** после подъёма версии — обновить пробу И убедиться, что она чистит `api\in|out` перед стартом.
- 🔴 Окно **не запускать** для проверки API — проба гоняет `build_api().start()` в отрыве от GUI (быстро, без риска).
- 🔴 **АДАПТЕР БЕЗ ПРОБЫ = ЛОТЕРЕЯ (находка dup_scan, 29.11.2026).** `py_compile OK` НЕ значит «работает»: адаптер
  dup_scan компилировался, но падал на реальном вызове — **сигнатуры движка не были сверены**. **Перед написанием
  адаптера ОБЯЗАТЕЛЬНО прочитать движок** и выписать: что возвращает функция (словарь? список? кортеж?), что ждёт
  на входе. Только потом писать обработчик. Проба — обязательна, без неё задача НЕ закрыта.
- 🔴 **СВЕРКА СИГНАТУР — частая ловушка.** `dup_scan.find_dups()` возвращает **словарь**
  `{'files','size_groups','groups':[{'size','keep','extra'}],'waste','errors'}`, а не список; `move_extras()` ждёт
  список пар `(path, mtime)`, а не `groups`. Итерация словаря/передача структуры не туда → пустой или битый результат.
- 🔴 **`read=False` в каркасе = ТРЕБОВАНИЕ `apply`.** Чисто читающую команду (напр. `run` в режиме `report`) регистрируй
  **read-командой** (`read=True`), а защиту write-ветки держи **ВНУТРИ** обработчика (`if mode=='move' and cmd.get('apply')`).
  Иначе каркас отвергнет нормальный отчёт («write-команда: нужен флаг apply»).
- 🔴 **Движок может быть КЛАССОМ, а не функцией (находка orphan_scan, 29.11.2026).** У `orphan_scan` движок — класс
  `OrphanScanner`: адаптер создаёт экземпляр (`d.OrphanScanner()`), зовёт `scan(roots=...)`, а результат читает из
  **атрибутов** (`stats`, `orphans`, `model_elsewhere_list`, `distribution`) — потому что `scan()` **возвращает `None`**.
  Сверяй: функция это или метод; что возвращает; где лежит результат (return или self.*).

### ГРАБЛИ, ПРОВЕРЕННЫЕ ТЕСТОМ 28/28 (28.11.2026, PLM V221)

- **Write без `apply` отвергается ДО обработчика:** ответ `{ok:false, dry_run:true, error:"write-команда: нужен флаг apply: true"}`.
  Это **норма** (защита каркаса). В пробе write-команды проверяй именно так — ждать `ok:false`, а не результат.
- **Ошибка БД не роняет API:** `db_query` на несуществующей таблице → `{ok:false, error:"OperationalError: no such table: ..."}`
  + короткий `trace`. Цикл жив. Поэтому в пробе указывай **реальные** имена таблиц (у PLM — `snapshots`, `items`, `params`…,
  а НЕ `files`), иначе получишь ложный «провал».
- **`db_repair` — write:** без `apply` даёт отказ; с `apply` запускает реальную починку (не гонять без нужды).
- **Долгие команды на большой базе** (`db_stats`, `db_tables`, `db_doctor` на 1.6 ГБ) идут **десятки секунд** →
  пробу запускать **фоном** (`Start-Process` + лог в `D:\AI\log\urn\cline\`), а не в 30-секундном таймауте консоли.
  Python буферизует stdout при редиректе — лог появится **в конце** прогона.

### ГРАБЛИ, ПРОВЕРЕННЫЕ ПРОБОЙ 12/12 (29.11.2026, dup_scan — третий носитель)

- **Адаптер был написан вслепую → 3 бага.** `h_run` итерировал результат движка как список (движок вернул словарь);
  `move_extras` получил `groups` вместо списка пар; `run` был `read=False` (требовал `apply` даже для отчёта).
  Проба вскрыла всё за один прогон. **Вывод: писать адаптер ТОЛЬКО после чтения движка.**
- **Проба ОБЯЗАНА чистить `api\in` и `api\out` перед стартом.** Иначе `raw()` прочитает **старый ответ** из `out`
  (имена файлов `c%06d.json`/`dup%02d.json` совпадают между прогонами) и даст ложные «OK»/«FAIL» без реального вызова.
  В `_probe_dup_live.py` для этого есть `clean_api()` — вызывается в начале `main()` и после `api.stop()`.
- **Фикстура пробы — РАЗНОЕ содержимое в разных парах.** Если все «двойники» имеют один и тот же контент, они
  соберутся в **одну** группу (sha1 совпал), а не в две. Тест «2 группы» упадёт на верном коде.
- **Запись JSON-настроек — СОХРАНЯЙ СТИЛЬ ИСХОДНОГО ФАЙЛА (находка cmnm_scan, 29.11.2026).** Три вещи: (1) `newline=''`
  (иначе Windows даёт CRLF вместо LF); (2) `indent` как в исходнике (у dup_scan `1`, у cmnm_scan `2`); (3) **финальный `\n`
  только если он был** (прочитать `tail_nl = open(p,'rb').read()[-1:]==b'\n'` перед записью). Иначе — ложный `M` в git
  («No newline at end of file» или смена отступов). Универсальный шаблон — в `cmnm_scan_api_adapter.py::h_settings_set`.
- **`run` в режиме `report` — read-команда.** Регистрировать `read=True`; перенос (`mode=move`) защищать **внутри**
  обработчика флагом `apply`. Проверка пробы: `mode=move` без `apply` → `moved=None` (файлы на месте);
  `mode=move`+`apply` → `moved>=1` (перенос в `_trash_dup`).
- **Переносимость:** после добавления API прогнать `tool_contract.py` → **«контрактов: N, проблемных: 0»**
  (жёстких путей `D:\AI`/`C:\` в `*_api*.py` быть не должно).

## КОНТРАКТ ОБМЕНА (частный случай; общее — `Prog\SKILL_prog_python_fileexchange.md`)

**Общие правила файлового обмена (гонки, атомарность, захват, карантин, poll vs события) — в системном скилле
`Prog\SKILL_prog_python_fileexchange.md`.** Здесь — только **частный контракт** API-слоя дома:

- **Маска:** каркас берёт **строго `*.json`** (`f.endswith('.json')`) — временные файлы вне выборки.
- **Имена команд:** имя файла возвращает `send()` — у `api_tools` `agent%06d.json` (уникальные внутри процесса), у checks монотонный `c%06d.json` (`checks_api.py:255`). **Контракт потребителя:** клиент обязан вызвать `api.start()` перед `send(cmd, **params)` (`checks_api.py:94`); `send` возвращает имя файла, `receive(name)` ждёт ответ (`checks_api.py:251/262`).
- **Порядок:** `poll_once` → `exec` → `_answer` → `_unlink` (удаление **после** обработки).
- **Чистка:** `in` — файл удаляется после обработки + `_purge_stale_in(600)`; `out` — ротор `keep_out=200` (см. «ЗАКОН ПИСАРЯ»).
- **TODO (решение владельца, 30.11.2026):** атомарная запись `tmp`+`os.replace` с повтором — **в обе стороны**;
  **захват команды до исполнения** (против двойного исполнения при параллельных процессах); карантин переименованием.
  Детали и границы — в системном скилле.

## ⚡ ТУРБО-РЕЖИМ КАРКАСА (poll=0.02, 30.11.2026)

**Замер (живой, 30.11.2026):** `api_call` при `poll=1.5` = **1502 мс/вызов**; при `poll=0.02` = **22 мс/вызов**
(ускорение в **~68 раз**). Все 19 каркасов переведены на турбо.

| poll | мс/вызов |
|---|---|
| 1.5 с (было) | 1502 |
| 0.2 с | 202 |
| 0.05 с | 52 |
| **0.02 с (стало)** | **22** |

- **Адаптивный `_loop`:** после работы — пауза `poll` (0.02); в простое плавно растёт до `idle_max` (0.5 с),
  чтобы простаивающий поток не жёг CPU и не дёргал антивирус. Первый файл всё равно ловится за ~20 мс.
- **Клиент `api_tools.api_call`** ждёт ответ шагом **0.01 с** (было 0.1) — без этого турбо не виден.
- **Безопасно для диска (замер):** `os.listdir` маленькой папки = **8.5 мкс** — это **кэш каталога в RAM**,
  диск не трогается. При `poll=0.02` нагрузка = **~0.39 мс CPU/с** (0.04% ядра) — **РАСЧЁТ** (8.5 мкс × ~45/с),
  локально, пустая папка; на шаре — на порядки больше. SSD от чтения не изнашивается. **Единственный риск — антивирус** (много событий) → лечится адаптивом/исключением `api\`.
- **Стоимость батареи проб** упала в ~10 раз (dup_scan 18 с → 1.8 с; вся батарея 19 проб ~6 мин → ~60 с).
- **Гонка при турбо:** пробы идут ~1.6 с, подпроцесс не успевает освободить ресурсы → следующий стартует поверх
  (мигающие провалы на разных программах). **Лечение:** пауза 0.8 с между пробами в `_probe_all_tools.py`.
- **`watchdog`** (события ОС) — не используем: внешняя зависимость, каркас держим на **чистой stdlib**.

## 🔴 ЧИСТОТА ФАЙЛОВ API — ЗАКОН ПИСАРЯ (30.11.2026)

> **ПИСАРЬ УБИРАЕТ ЗА СОБОЙ САМ.** Чистоту файлов API соблюдает **тот, кто пишет, — сам каркас программы**,
> а **не клиент**. Это закон дома, не пожелание.

**Почему так (простая причина):** программу могут **скопировать на другой диск или машину** (класс Р —
самодостаточная папка). Туда будет писать **чужой клиент** (чужой скрипт, человек, другой ПК) — он про наши
правила не знает. Единственный, кто есть **всегда и везде** рядом с файлами, — это **каркас самой программы**.
Значит, **чистить обязан он**. Клиент лишь помогает (удаляет прочитанное), но **за чистоту НЕ отвечает**.

**Что это значит на практике (каркас `AgentApi`):**

| Папка | Кто чистит | Как |
|---|---|---|
| `api\in\` | **каркас** | файл-команда удаляется **после обработки** (`_unlink`); плюс `_purge_stale_in(600)` — «осиротевшие» команды (клиент упал, не дочитав) старше 10 мин |
| `api\out\` | **каркас** | `_rotate_out()` — держим последние `keep_out=200` ответов, старые удаляются. Журнал `_api_journal.log` **не трогаем** |
| `api\out\_api_journal.log` | — | журнал растёт медленно, хранится как лог (в git не идёт — `.gitignore`) |

- **Живой случай (30.11.2026):** у PLM в `out\` накопилось **187 файлов** — ротора не было. Ротор раскатан
  на **все 19 каркасов** (было только у dup_scan).
- **Клиент `api_tools.api_call`** дополнительно удаляет прочитанный `out`-файл — **двойная защита**, но
  **не замена** каркасной чистке.
- **Новая программа:** копируя каркас, **не вырезай** `_rotate_out`/`_purge_stale_in` — иначе копия начнёт копить мусор.
- **Проверка чистоты:** `python D:\AI\log\urn\cline\roll_rotate.py` (dry-run покажет, у кого нет ротора). *(исторический пример, файла может не быть)*

**🔴 Красная линия (кратко):** *файлы API чистит ПИСАРЬ — каркас программы, а не клиент. Копия программы
на любой машине должна оставаться чистой сама.*

### ПРОГОН ТЕСТА API (шаблон)

- Скрипты-шаблоны (бери ближайший по классу):
  - `D:\AI\PROBA\agent_api_probe\_probe_api_all.py` — PLM (21 команда + проверки защиты) → `PROBE_API_ALL OK (N/N)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_ca_live.py` — config_audit (8 команд, класс Р) → `PROBE_CA_LIVE OK (10/10)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_dup_live.py` — dup_scan (6 команд, класс Р, **с `clean_api()`**) → `PROBE_DUP_LIVE OK (12/12)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_cmnm_live.py` — cmnm_scan (6 команд, класс Р, **с `clean_api()`**, фикстура с Creo-заголовком CMNM) → `PROBE_CMNM_LIVE OK (11/11)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_orphan_live.py` — orphan_scan (6 команд, класс Р, **с `clean_api()`**, фикстура: .drw с моделью рядом и без) → `PROBE_ORPHAN_LIVE OK (13/13)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_hol_live.py` — hol_check (6 команд, класс Р, **с `clean_api()`**, фикстура: .hol с разорванным именем колонки) → `PROBE_HOL_LIVE OK (12/12)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_drw_live.py` — drawing_audit (6 команд, класс Р, **с `clean_api()`**, фикстура: настоящий PDF через pymupdf) → `PROBE_DRW_LIVE OK (11/11)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_lc_live.py` — log_clean (7 команд, класс Р, **с `clean_api()`**, фикстура: старый лог 60 дней + свежий; проверка write+apply) → `PROBE_LC_LIVE OK (13/13)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_ml_live.py` — make_lst (7 команд, класс Р, **с `clean_api()`**, запись в ВРЕМЕННУЮ папку, не на Z:; проверка build read + write apply) → `PROBE_ML_LIVE OK (13/13)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_pv_live.py` — purge_versions (7 команд, класс Р, **с `clean_api()`**, фикстура: model.prt.1/2/3; проверка preview read + execute apply+бэкап) → `PROBE_PV_LIVE OK (12/12)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_nv_live.py` — navigator (9 команд, класс Р, **с `clean_api()`**, поиск на реальных базах дома) → `PROBE_NV_LIVE OK (13/13)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_rl_live.py` — rules (9 команд, класс Р, **с `clean_api()`**, читает реальный rules.json) → `PROBE_RL_LIVE OK (11/11)`. *(исторический пример, файла может не быть)*
  - `D:\AI\PROBA\agent_api_probe\_probe_chk_live.py` — checks (5 команд, класс Р, **с `clean_api()`**, прогон `scope=house` — число проверок не фиксировать, требовать свежей пробы по UP-018) → `PROBE_CHK_LIVE OK`. *(исторический пример, файла может не быть)*
  - `_probe_ex_live.py` — excel (7, класс Р, цикл build→read XLSX) → 9/9.
  - `_probe_dbp_live.py` — db_profile (7, класс B, профиль реальных баз) → 9/9.
  - `_probe_svc_live.py` — services_live (6, класс B, проверка портов) → 8/8.
  - `_probe_bp_live.py` — batch_params (7, класс Ж, plan без Creo) → 8/8.
  - `_probe_pr_live.py` — plan_run (6, класс Ж, validate/from_bp) → 8/8.
  - `_probe_prc_live.py` — postregen_clean (7, класс Ж, plan на пустой папке) → 7/7.
- Запуск: `Start-Process python -ArgumentList '-X','utf8','<путь>\_probe_api_all.py'` (фоном, лог в урну).
- 🔴 **ПЕРЕД ПРОБОЙ — ЧИСТИТЬ `api\in` и `api\out`** (иначе `raw()` прочитает старый ответ из `out` и соврёт). См. `clean_api()` в `_probe_dup_live.py`.
- **ПРОВЕРКА ВСЕХ НОСИТЕЛЕЙ СРАЗУ:** `D:\AI\PROBA\agent_api_probe\_probe_all_tools.py` — гоняет все 7 проб подпроцессами, *(исторический пример, файла может не быть)*
  печатает `ALL_PROBES OK (7/7)`. Запускать **фоном** (PLM-проба ~48 с, лимит консоли 30 с): `Start-Process python -ArgumentList '-X','utf8','<путь>\_probe_all_tools.py'` + лог в урну.
- Что проверять обязательно: `schema` = число команд; write-без-`apply` → отказ; `db_query` не-SELECT → отказ;
  `db_info.writable` = `False` для `Z:`; `settings_set` → есть `backup`; **реальный поиск/действие на временной фикстуре** (не только `ok:true`).
- 🔴 После правки каркаса/адаптера — пересобрать манифест: `python make_version_json.py "<notes>"` + `--verify`.

## ПОРЯДОК ПОДКЛЮЧЕНИЯ К НОВОЙ ПРОГРАММЕ (чек-лист)

1. Разведка: движок, окно, настройки, база программы (`tool.json`, README).
2. Скопировать проверенный каркас → `<программа>_api.py` в папку программы.
3. **Прочитать движок** и выписать сигнатуры ключевых функций (что возвращают, что ждут) — **до** написания адаптера.
4. Написать `<программа>_api_adapter.py` — тонкий, команды A–E по её модулям; **write-команды через `read=False`**, read — через `read=True`.
5. Пробу в `D:\AI\PROBA` (не в боевой папке): `ping/schema/status/settings_get/...` — все OK; **проба чистит `api\in|out`** и гоняет **реальное действие на временной фикстуре**.
6. Встроить запуск в окно (`run_gui`) + вкладку «API» (живой журнал).
7. Раздел «API» в README программы + `.gitignore` → `api/in/`, `api/out/`.
8. Релиз по чек-листу программы; для PLM — `AGENTS.md` §7 (APP_VERSION → манифест → тесты → адресный git).

## 🔴 ЕДИНЫЙ БЛОК «API» В README КАЖДОЙ ПРОГРАММЫ (обязателен)

Чтобы по одному взгляду в README было ясно **есть ли API у программы и как он работает**, в каждый
README подпрограммы вставляется блок из **двух вариантов** (выбрать нужный). Место — сразу после
вводного абзаца, перед первым `---`.

### Вариант А — у программы ЕСТЬ API (шаблон; заполняется фактами)

```markdown
## 🔌 API: УПРАВЛЕНИЕ БЕЗ ВСПОМОГАТЕЛЬНЫХ СКРИПТОВ (V<N>, <дата>)

Есть. ИИ (или внешний вызов) кладёт JSON-команду в `api\in\<имя>.json` — программа исполняет её
**своим методом** (как кнопку) и кладёт ответ в `api\out\<имя>.json`. **Внешних скриптов-обёрток нет.**

- **Каркас:** `<программа>_api.py` — транспорт `in|out`, поток, реестр команд, `schema`.
- **Адаптер:** `<программа>_api_adapter.py` — **N команд**: <перечислить коротко>.
- **Окно:** вкладка **«API»** — живой журнал (`api\out\_api_journal.log`).
- **Безопасность:** read свободно; write — только с флагом `"apply": true`; `<правила программы>`.
- **Пример:** `{"cmd": "<команда>"}` → ответ.
```

### Вариант Б — у программы API НЕТ (шаблон)

```markdown
## 🔌 API

**API у программы нет.** Управление — только через её `.bat`-вход (ОКНО), движок (CLI) и инструменты
агента. Файлового API `api\in|out` эта программа не несёт (см. `D:\AI\repo\CORE\SKILL_core_api.md`).
```

**Правило:** блок обязателен в README **каждой** программы класса Р; в старых README — дописать при
первом касании. Проверка «у кого есть API» — быстрый обход папок агента (искать `*_api.py`).

## 🚀 ПРЯМОЕ УПРАВЛЕНИЕ ЧЕРЕЗ АГЕНТА: ЗАПУСК ЛЮБОЙ ПРОГРАММЫ (09.12.2026)

Три моста дома и их честные зоны:

| Мост | Что делает | Руки Агента |
|---|---|---|
| **CLI** | движок/бат программы в фоне, журнал запуска | `prog_run(program,args)`, `prog_state` |
| **GUI** | видимое окно программы (в нём же живёт API-поток) | HTTP `/tool wiz_run_gui`, `GET /api/subprograms` |
| **API** | `api\in\*.json` → программа → `api\out\*.json` + `_api_journal.log` | `api_call`, `api_schema`, `prog_bridge_call` |
| **HTML** | витрина v16 (порт 8765) и отчёты программы | `ui\index.html`, `/router/`, README/логи/отчёты |

**СТАРТ ЛЮБОЙ ПРОГРАММЫ БЕЗ ОКНА (главный механизм):**
`prog_api_start(program)` поднимает `prog_host.py <id>` — headless-хост находит `<id>_api_adapter.py`
(или первый `*_api_adapter.py` папки), вызывает `build_api().start()` и держит поток. Команды идут
штатным транспортом `api\in|out`; ответ читается из `api\out`. `prog_api_state` показывает адаптер,
PID моста, окно и CLI; `prog_api_stop` гасит только мост, окно не трогает. `prog_bridge_matrix` —
матрица всех программ (tool.json, `commands`, адаптер, GUI, живой мост).

**Один исполнитель (закон):** если окно программы уже живёт (PID в `programs.json`), headless-хост
не поднимается — API-поток уже в окне. Два поллера `api\in` = двойное исполнение команд, это запрещено.

**Вызов в один шаг:** `prog_bridge_call(program, cmd, params, start=1)` сам поднимает мост, если его
нет, затем зовёт `api_tools.api_call(...)`. В витрине это кнопки «API-мост / Стоп моста» и быстрые
команды программы (из `tool.json commands` + связанные read-инструменты Агента).

**Как смотреть с ОБЕИХ сторон:**
- со стороны Агента: `GET /api/subprograms` (карточки), `POST /tool {name:api_call,...}`,
  `POST /api/subprograms/<id>/run|apply`, `/api/omni/logs|reports|settings`;
- со стороны программы: `api\in\<name>.json` (что пришло), `api\out\<name>.json` (что ушло),
  `api\out\_api_journal.log` (время/команда/ошибка), вкладка «API» её GUI, `.busy`/`.bad` захват;
- со стороны процесса: `prog_state`, `tasklist /FI "PID eq <pid>"`, лог `D:\AI\log\bridge\<id>_api.log`.

**Чтение / правка / обратная связь:** read-команды (`status`, `settings_get`, `log_list`, `log_tail`,
`db_info`, `db_view`, `db_query`, `schema`, `ping`) — свободно. Write (`settings_set`, `db_export`,
`run` с записью) — только `"apply": true`; настройки — через реестр программы с бэкапом `.pre_`.
Ответ всегда JSON в `api\out`; ошибка — честный `ok:false/code`, а не 200-успех.

**Варианты тестов при прямом управлении (минимум 8):**
1. `schema`/`ping` через `prog_bridge_call(start=1)` — мост поднялся, команды видны.
2. `status` — сверка settings-путей и версии.
3. `settings_get` → `settings_set` тестового ключа с `apply:true` → `settings_get` → вернуть исходное.
4. `log_list` → `log_tail` — чтение журнала без окна.
5. `db_info`/`db_view`/SELECT-`db_query` — БД только ro.
6. Файловый тест: вручную положить `api\in\probe.json` (`{"cmd":"status"}`) → дождаться `api\out\probe.json`.
7. Конкурентность: два вызова подряд — ответы разными именами, журнал без потерь; повтор с GUI-окном
   должен дать отказ «окно уже работает», а не второй поллер.
8. Обрыв: `prog_api_stop` → `status` даёт честный «мост не запущен»; `prog_api_start` снова поднимает.
9. Витрина: протухший токен → вход; выбор программы → README/настройки/логи только её (без чужих полей).

**Грабли:** не запускать `*_api_adapter.py` как скрипт (он только собирает команды — нужен хост);
не писать в `api\in` мимо каркаса (ротор/чистка — закон писаря); не держать второй мост рядом с окном;
после перезапуска Агента мост остаётся жив (PID в `data\bridge_hosts\<id>.json`) — гасить явно.

## CLI-МОСТ ПОДПРОГРАММ (UP-017.3, нога 12)

Data-команды CLI — только через реестр-контракт `cli_call` (`ctl.py:264`), диспетчер `sub` (`ctl.py:345–381`); прямые вызовы `*_tools.py` запрещены; `up/down/status` — сервисный слой портов/pid (UP-011). Ручки: ping/status/settings_get/settings_set/settings_export/db_view/db_export/log_tail/run/apply по `frame_reference.json`.

## 🌐 AGENT HTTP: WILDCARD-РОУТЫ, POST BODY И DELETE (09.12.2026)

Новый API внутри Агента (не отдельной программы) проходит **четыре слоя**; пропуск любого = 404/500:

1. **`web\registry.py`** — запись в `ROUTES_GET`/`ROUTES_POST`/`ROUTES_DELETE` (уровень `token|admin|public`,
   owner-модуль). Для семейства путей — `"/api/plm/*": ("token", "plm")`.
2. **resolver** — `resolve_get` и `dispatch_post` должны знать wildcard:
   `if p.startswith("/api/plm/"): rec = ROUTES_GET.get("/api/plm/*")`; для DELETE — `dispatch_delete`.
3. **`http_handlers.py`** — `do_DELETE` + `registry.dispatch_delete`; GET/POST уже есть,
   `do_PUT` нет. DELETE body читать тем же `_body()`.
4. **owner-модуль** (`web\routes_plm.py`) — `handle_get/handle_post/handle_delete` возвращают `True`,
   когда ответили; иначе `False` → реестр даёт 404.

**POST body — две формы (эта сессия):** `routes_omni.handle_post(handler,p,b)` получает **bytes**, а
`routes_plm.handle_post(handler,p,b)` — уже **dict** (парсит `http_handlers._body`). Нормализация:

```python
data = body if isinstance(body, dict) else json.loads(body.decode("utf-8") or "{}")
```

**Проверки:** `py_compile` всех слоёв; `do_DELETE` реально вызвать (`Invoke-RestMethod -Method Delete`);
wildcard GET/POST/DELETE — по одному запросу; `git diff` по registry/http_handlers/routes; smoke.

**Грабли:** `ROUTES_GET["/api/plm/*"]` без `resolve_get` → 404; `handle_get` без `startswith` → 404;
DELETE без `ROUTES_DELETE` → 405; чтение body дважды (`rfile.read`) → пустой JSON. Контракт уровня —
`web\registry.py` + `CORE\SKILL_core_api.md`; писать хендлеры в `plm_nav_api.py` и не дублировать движок.

## CHECKS API: `fix` остаётся в движке, наружу — `fixable` (09.12.2026)

`checks.py` может хранить в паспорте проверки **callable** `fix` для автоисправления. Его **нельзя**
отдавать в `GET /api/checks`: `json.dumps` падает `Object of type function is not JSON serializable` → 500.
Правильно:

- `checks.registry()` исключает `fix` и отдаёт `fixable: bool`;
- сама функция остаётся в `CHECKS` и вызывается только через `POST /api/checks/apply {"id": "..."}`;
- `run_one()` добавляет `fixable` в строки прогона;
- в UI кнопка «Исправить (Apply)» показывается только при `fixable`.

Проверка: `GET /api/checks` → 200 JSON; `POST /api/checks/apply` без `fix` → честный `400`.

## РОДСТВЕННЫЕ СКИЛЛЫ

- **`CORE\SKILL_core_edit_gotchas.md`** — правка файлов дома (якоря, лимиты 5 КБ, кодировки). НЕ про архитектуру API.
- **`AUDIT\SKILL_audit_program.md`** — аудит программ дома (одна база, одни настройки). API — механизм, аудит — проверка.
- **`PROGRAM_REGISTRY.md`** (`tools\agent\dev\`) — паспорт класса Р (своя папка, логи, переносимость).
- **`Prog\SKILL_prog_windows_gui.md`** — Tkinter-стандарт окон дома (`ui_common`, `Thread + root.after`, README/СТОП) для вкладки «API».
- **`Python\SKILL_python_hidden_run.md`** — стандарт тихого запуска; проверка `checks.py:105–110` (прогон по 27 папкам, нарушения — `log\reports\REPORT_checks_run_*.md`).

