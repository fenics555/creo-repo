---
name: prog_plm_nav
system: Prog
description: Use when: строится или правится PLM Navigator /plm/ (P0-P2), API /api/plm/*, FTS5 plm_search, occurrences, compare, consolidated BOM, docx-экспорт, plm_top_assemblies
when: PLM Navigator, /plm/, plm_nav_api, plm_top_assemblies, tops, facets, compare, occurrences, variants, revisions, plm_search, FTS5, consolidated BOM, docx, plm_reader V228, local db vs Z
priority: high
date: 09.12.2026
executor: Кило
---

# PLM NAVIGATOR `/plm/` — архитектура P0–P2 (V228)

Источник архитектуры: `D:\AI\CAD_PLM_LIBRARY\07_NEXT_GEN_PLM_UI_AND_FILTERS.md`.
Код: `plm_nav_api.py`, `plm_nav_tools.py`, `web\routes_plm.py`, `web\registry.py`, `ui\plm\*`,
`dev\smoke_plm_nav.py`; БД — `plm_reader\db\plm_reader.db` (**только локальная**), `Z:\` не трогать.

## 1. Слои и маршрут

```
ui/plm/* → /api/plm/* → plm_nav_api.py → SQLite (mode=ro) → plm_reader (schema 7)
```
- `/plm/` публичная страница; API — `token`; write — только scan/worker с `apply=true`.
- `web/registry.py`: `/plm`, `/plm/*`, `/api/plm/*` + `resolve_get`, wildcard POST/DELETE.
- Браузер не открывает SQLite; filters/facets считает сервер.

## 2. API (read-only, кроме apply)

| Метод | Путь | Назначение |
|---|---|---|
| GET | `/api/plm/tops` | верхние сборки (`n_down>0,n_up=0`), пагинация/фильтры |
| GET | `/api/plm/node/<model>` | паспорт + media/drawing + real-счётчики |
| GET | `/api/plm/children|parents` | обход по graph_edges с каналами/шумом |
| GET | `/api/plm/search?q=` | FTS5 `plm_search`, fallback LIKE |
| GET | `/api/plm/facets` | счётчики каналов/видов/статусов, кэш 30 с |
| POST | `/api/plm/query` | серверная фильтрация/обход |
| GET | `/api/plm/bom/consolidated` | recursive CTE, qty, CSV/HTML |
| POST | `/api/plm/compare` | ADD/DEL/MOD/SAME, Structured/Consolidated |
| GET/POST/DELETE | `/api/plm/views` | срезы в `data\plm_views.json` |
| GET | `/api/plm/occurrences` | `occurrences` (parent/child/instance_path/refset/load_state/qty) |
| GET | `/api/plm/variants` | `family` + `links.source='family'` |
| GET | `/api/plm/revisions` | `changes`/`history`/`arch_dim_ch` |
| GET | `/api/plm/export?format=docx|html` | отчёт по модели |
| GET/POST | `/api/plm/scan/status`, `/scan/start`, `/worker/run` | состояние/скан/worker (apply) |

Tool чата: **`plm_top_assemblies`** (`plm_nav_tools.py`), read-only tops.

## 3. Локальная БД и схема 7

- Схема: 33 таблицы; `occurrences(parent,child,instance_path,refset,load_state,qty,transform,source)`;
  `graph_nodes/edges.status/system/confidence`; `plm_search` FTS5.
- Миграции: `0→1…6→7`; бэкап `backup\pre_migrate_*_vN.db` обязателен.
- **Всегда `--db`**: `python plm_database.py migrate --db <локальная>`; без `--db` `_arg_db()` уйдёт
  на активную шару (`Z:`), что запрещено.
- FTS5 создаёт **shadow-таблицы** `plm_search_*`; smoke/тесты фильтруют `startswith("plm_search")`.
  `plm_search` не входит в `plm_database.SCHEMA` — `check` её не аудирует (слепая зона).
- Отсутствующие CATIA/NX-поля (`refset`, `load_state`, F/N, RefDes) показывать `—`, не выдумывать.

## 4. Фильтры/режимы

- Объект: kind/designation/name/material/rev/folder/date/n_down/n_up/preview/drawing.
- Связи: channel `db/family/inherit/mentions/dwg/mfg`, kind `structure/variant/inherit/derive/copy`,
  direction, depth, qty, origin, status.
- Шум: крепёж DIN/ISO/ГОСТ, одиночки, дубли, service (`SBORKA_MM/MFG_NC/MM_PART/TEMPLATE`),
  mentions, built.
- Пресеты: Состав · Технология (inherit+mfg) · Где применяется · Сводный BOM · Изменения · Без шума.
- Граф: цвета `sync` green, `desync` orange, `broken` red, `built` grey, `unverified` blue; каналы
  structure/inherit/dwg/mfg/family + легенда.

**Грабли:** `n_up/n_down` в `graph_nodes` засоряются built-рёбрами → tops считать по `links` real;
BOM исключает `origin='built'`; рёбра UI должны нести `status/system` (иначе Compass-цвета мертвы);
`graph_nodes`/`edges` после rebuild должны сохранять status (иначе NULL).

## 5. Consolidated и compare

- BOM: `WITH RECURSIVE`, `instr(path,'>'||child)=0` защита от циклов, `SUM(qty)`, GROUP BY child;
  CSV/HTML через `_bom_csv/_bom_html`; корень не должен попадать в состав.
- Compare: `_structure` по `links` real; basis `designation|designation_rev|model`; structured
  (path+key) / consolidated (key); секции Complete/Differences/Common/Unique Left/Unique Right;
  операции ADD (left-only) / DEL (right-only) / MOD (attrs) / SAME.
- `views`: `data\plm_views.json`, Lock + tmp+`os.replace`; DELETE через `do_DELETE`.

## 6. `.docx` на чистом stdlib (§docx)

Минимальный OOXML: `[Content_Types].xml`, `_rels/.rels`, `word/document.xml`; содержимое — `<w:p>`,
`<w:tbl>`; всё экранировать `html.escape`.

```python
import io, zipfile, html
def docx_bytes(title, rows):
    esc = lambda s: html.escape(str(s or ""), quote=False)
    trs = "".join("<w:tr><w:tc><w:p><w:r><w:t>%s</w:t></w:r></w:p></w:tc></w:tr>" % esc(r) for r in rows)
    doc = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
           '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
           '<w:body><w:p><w:r><w:t>%s</w:t></w:r></w:p><w:tbl>%s</w:tbl></w:body></w:document>' % (esc(title), trs))
    ct = ('<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>')
    rels = ('<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct); z.writestr("_rels/.rels", rels); z.writestr("word/document.xml", doc)
    return buf.getvalue()
```

Проверка: `zipfile.ZipFile(f).testzip() is None`, части `word/document.xml` на месте; Content-Type
`application/vnd.openxmlformats-officedocument.wordprocessingml.document`. Без python-docx и без сети.

## 7. UI `/plm/`

- 4 зоны: topbar (поиск/режимы/состояние) · фильтры/facets/срезы · центр (Топ/Дерево/Граф/BOM/
  Сравнение/Где/Админ) · правая карточка.
- Карточка: вкладки **Паспорт / Исполнения / Вхождения / История ревизий**; `.docx`; чат-контекст.
- Превью — fetch с `X-Token` + blob URL (не `<img src>`); lazy через IntersectionObserver.
- `plm_chat_context` в localStorage → `/?plm_context=1`; Агент подставляет draft в чат.

## 8. Проверки/релиз

- `py_compile`, `node --check ui\plm\plm.js`, `dev\smoke_plm_nav.py` (`schema_expected=7`),
  `plm_reader smoke`/`tests` (26), `make_version_json.py` + `--verify`.
- Playwright: tops, preview, facets, compare, views, FTS, occurrences, variants, revisions, docx,
  `console.error = 0`.
- V228: `APP_VERSION`, `tool.json.version`, `version.json schema=7`; pre-push `bridge_check` + smoke.

## 8. Суточный планировщик `plm_scheduler.py` (09.12.2026)

- Файл расписания: `D:\AI\tools\agent\data\plm_schedule.json`; элемент
  `{id,time:"HH:MM",enabled,tasks,last_run,last_status}`.
- Задачи: `scan`, `build_links`, `graph_build`, `db_worker`, `auto_maintain`, `doctor`.
- Tick: фоновой поток 20 с; запуск только если `time == HH:MM` и `last_run` не начинается с
  `today HH:MM` (один раз в минуту, без дублей). Только локальная БД; `Z:/UNC` запрещены.
- CLI: `python -m plm_scheduler --list|--add HH:MM task1,task2|--remove ID|--run-now ID`.
- HTTP: `GET/POST /api/plm/schedule`, `DELETE /api/plm/schedule/<id>`,
  `POST /api/plm/schedule/<id>/run` с обязательным `apply=true`.
- Адаптер подпрограммы: команды `schedule_list`, `schedule_run` (`plm_api_adapter.py` + `tool.json`).
- UI `/plm/`: режим «Планировщик» — время, чекбоксы задач, таблица, «Запустить»/«Удалить».
- Проверка: `smoke_plm_nav.py` делает `schedule_add/list/remove`; `run-now` для `doctor` — `OK`.
- Тикер стартует из `agent.py`; `PLM_SCHED_TICK=0` отключает для тестов.

**Стоп-лист:** не писать в БД PLM из UI; не трогать `Z:\`; не запускать `migrate` без `--db`; не выдумывать
статусы/поля; не грузить все BLOB/узлы в браузер.
