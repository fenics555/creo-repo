---
name: python_plm_reader_commands
system: Команды
description: Use when: работа с PLM Reader (D:\AI\tools\plm_reader, git `fenics555/plm_reader`): запуск, самопроверка (`smoke_plm_reader.py`), выпуск версии, CLI движка, грабли импорта
when: plm_reader, smoke, самопроверка, make_version_json, version.json, выпуск версии, APP_VERSION, манифест, engine.py, count, check, tree, changes, rename-plan, load_settings_file, circular import, folders, settings.json
date: 13.11.2026
priority: high
executor: Cline
---

# PLM READER: ПОЛЕЗНЫЕ PYTHON-КОМАНДЫ

Полная рутина — README инструмента (`D:\AI\tools\plm_reader\README.md`); здесь — быстрый вызов.

```powershell
cd D:\AI\tools\plm_reader
python _smoke_v87.py                      # самопроверка без GUI-участия (граф + 5 секций GenealogyWindow)
python make_version_json.py "<notes>"     # пересобрать манифест (номер берётся из APP_VERSION в plm_reader.py)
python plm_reader.py                      # запуск окна (или plm_reader_gui.bat)
python smoke_plm_reader.py                # самопроверка (33 core таблицы, FTS5 shadow — §9)
```

ВЫПУСК ВЕРСИИ — 3 обязательных шага (иначе шара обновление не увидит):
1. поднять `APP_VERSION` в `plm_reader.py`;
2. `python make_version_json.py "<кратко что нового>"`;
3. git push вместе с `version.json` (git — по `CORE\SKILL_core_parallel_legs.md`: только адресный `git add -- <пути>`).

ПРИЁМКА: `python _smoke_v87.py` → последняя строка `SMOKE OK`.
ГРАБЛИ: smoke устойчив к cp1251; GUI-часть проверяется программно (без дисплея) — визуал смотрит
человек. **Шара `Z:` агентами НЕ трогается** (закон владельца 14.10.2026) — `Powershell\SKILL_powershell_plm_reader_sync.md`.

---

## CLI ПРОГРАММЫ (проверено живым прогоном 23.10.2026)

Два модуля со своими аргументами:

```powershell
cd D:\AI\tools\plm_reader

# движок: чтение базы / проверки (код 0 на всех, кроме tree с -n)
python engine.py count                     # 5610 моделей · связей 24820 · деталей 44609 · 0.5 с
python engine.py check                     # лежачих 23052 · правленых 41877 · 4 счёта
python engine.py where <имя>               # где лежит модель
python engine.py changes --n 5             # история изменений
python engine.py tree --depth 1            # дерево (⚠ -n НЕ принимает, см. грабли)
python engine.py rename-plan --n 3         # сухой план переименования
python engine.py count --full              # полный пересчёт

python plm_reader.py --help                # без окна: --folder --csv --max-mb --no-recurse --history --history-csv
```

## ЗАКОН СКАНА (слово владельца, 23.10.2026) — «в базу не пишем, неизменённое пропускаем»

**Правило:** скан трогает базу ТОЛЬКО по изменившимся файлам. Неизменённый файл (совпали размер
И время) — **пропускается целиком**: он не читается, и по нему НЕ пишется ни `snapshots`,
ни `links`, ни `derived`, ни `changes`. В выводе он идёт в `skipped`.

**Живой код (движок, `engine.py` в `do_scan`):**
```python
old = prev.get(path)
if not full and old and int(old[9] or 0) == size and abs(float(old[10] or 0) - mtime) < 1.0:
    skipped += 1                     # НЕ изменился (размер+время) — НЕ читаем и не трогаем
    if old[11] is None or float(old[11] or 0) <= 0:   # только дозаполнить пустое «Создан»
        con.execute("UPDATE snapshots SET created=? WHERE path=?", (ctime, path))
    continue                          # ← выход ДО чтения: в базу не пишется ничего
```
Условие — **размер + время вместе** (`size` и `mtime`): если файл перезаписан с тем же размером,
время всё равно изменится → файл будет перечитан (это верно: содержимое могло поменяться).

**Исключение (одно):** галочка «перечитать всё» (`full=True`) или смена `PARSER_TAG`/правил
параметров (`param_sig`) → `eff_full=True` → пропуск НЕ работает, читается всё. Это не ошибка:
после смены правил разбора базу надо пересобрать.

**Проверка факта:** `skipped` в итоговой строке скана — «пропущено (без изменений) N».

---

## ГРАБЛИ CLI И ИМПОРТА (найдены аудитом 23.10.2026)

1. **`tree` не принимает `-n`.** `python engine.py tree --depth 1 -n 5` →
   `error: unrecognized arguments: -n` (код 2), хотя `--n` объявлен и у `changes` работает.
   **Обход:** для `tree` брать `--depth` и `-n` не передавать.
2. **Кириллица в выводе CLI при редиректе — мусор** (`?????? ?????: ????? 5610`).
   Это НЕ порча данных: запись/чтение UTF-8 верны; ломается только печать при перенаправлении.
   **Обход:** читать вывод как UTF-8 (`reconfigure`) или проверять числа, а не слова.
3. **Циклический импорт `plm_settings` ↔ `plm_reader`.** Внешний скрипт, импортирующий
   `plm_settings` **первым**, падает: `ImportError: cannot import name 'CURRENT_SETTINGS_VERSION'
   from partially initialized module 'plm_settings' (circular import)`.
   **Обход:** сначала `import plm_reader` (он регистрирует себя в `sys.modules`), затем `plm_settings`.
4. **`load_settings_file()` ПИШЕТ, а не только читает.** Функция переносит/архивирует старые файлы
   настроек (и правит живой `settings.json`). **Никогда не звать её из пробы по живому каталогу** —
   только на копии в изоляции. Живой факт 23.10.2026: проба перезаписала рабочие папки скана
   тестовыми значениями. Подробно — `repo\CORE\SKILL_core_edit_gotchas.md` §18.
5. **`folders`/`exclude` не приводятся к списку.** Если в файле настроек они строкой
   (`"Z:\A; Z:\B"`), программа примет строку как есть (в отличие от `db_mirror`, который чинится
   миграцией v2→v3). Проверять тип после правки файла вручную.

## ЧИСЛА БАЗЫ (на 23.10.2026, активная `plm_reader_20261002_160609.db`)

```
snapshots 46756 | links 24877 | derived 21187 | changes 122968 | folders 5590
mtime заполнен у 46756 (100%); created у 45653 (97.6%); seen — 18 меток скана
последняя правка файла на складе: 02.10.2026 16:05
правленых: месяц 931 · 3 мес 3167 · полгода 5542 · год 11432 · все 46756
новых (created): месяц 854 · 3 мес 1769 · полгода 3282 · год 45653
```
⚠️ «день» и «неделя» = **0**: склад не обновлялся 21 день. Это факт о складе, не дефект.

---

## ПОЛНЫЙ ГРАФ СВЯЗЕЙ — ТОЧНЫЕ ФОРМУЛЫ
> Единый дом формул, BLACKLIST, эндианизма, формата выхода, эталонов и замеров 170meta/171meta — `Creo\PLM\SKILL_creo_plmreader.md` §10 (перенесено 19.12.2026, слово владельца; правило «один факт — один дом»). Здесь — только вход. Источник кода: `D:\AI\tools\agent\creo_reverse_engineering\src\creo_links_new.py` + `EXAMPLES_CONNECTIONS.md` + `test_case_170meta_links.md`.

## ДВА КЛАССА ПРОИЗВОДСТВА: ЛИТЬЁ vs МЕХООБРАБОТКА
> Единый дом таблицы признаков, замеров ЦТКД, комплектности и цепочек — `Creo\PLM\SKILL_creo_plmreader.md` §11 (перенесено 19.12.2026, слово владельца). Здесь — только вход. Правило цепочки литья — `Creo\READ\SKILL_creo_read_core.md` §8.6.

```
ASSEMBLY/ASSEM_MFG → обработка ЧПУ (BOM изделия НЕТ, 220 из 245)
ASSEMBLY           → обычная сборка (BOM есть)
ASSEMBLY/CAST      → отливка
PART               → деталь (в т.ч. .prt с секциями SolidPersistTable — НЕ признак сборки!)
DRAWING            → чертёж
```


### Заполненность базы
```
links   24 877 | уникальных parent 15 897 | уникальных child 8 187  (из 46 756 моделей)
derived 21 187
changes 122 968
```
**Следствие:** «нет связей» у узла — **частая норма**, а не всегда дефект. Начинать с SQL, не с отрисовки.

### ТРИ ПРИЗРАКА «нет связей» (проверять по порядку)
1. **Связь ведёт в ШАБЛОН** → `SBORKA_MM` / `SBORKA_MFG` / `MM_PART` / `MFG_NC` вырезаны фильтром
   `plm_graph.py:545` → оба конца обрезаны → узел одинок.
   *Живой пример:* `170META-1-02-ЯЩИК-НИЗ-ЛИТНИК` имеет **ровно 1 связь** — с `SBORKA_MFG` (qty=31).
2. **Связь не собрана движком.** У `..._Z` (заготовка) `links=0`, `derived=0` — движок **не читает
   `inherit_from_master`** (мастер-модель).
3. **Обрезка лимитами:** `total > 120` / `slice(0,25)` в обходе графа.

### Словарь связей, которых ДВИЖОК НЕ СОБИРАЕТ (эталон — тест-кейс 170meta)
Источник: `tools\agent\creo_reverse_engineering\test_case_170meta_links.md` (готовый чек-лист «провал/успех»).

| Тип связи | Как искать | Признак в файле |
|---|---|---|
| `bom_component` | состав сборки | секция `SolidPersistTable` / схема `d N (имя.PRT)` — **работает только в `.asm`** |
| `inherit_from_master` | заготовка → мастер-модель | маркер **`Base_Part`** или суффикс **`_z`** |
| `mfg_tool_for` | инструмент | `T0010`, `T0005`, `FR50`, `T0001` |
| `mfg_operation_of` | операция | `CHIST`, `CENTR`, `SV10`, `OP020`, `GRAVIROVKA`, `POLUCHIST-` |
| `mfg_fixture_for` | оснастка | `10X1-D12`, `CENTROVKA.PRT`, `DISKOVAYA.PRT`, `ЦТКД_...-PSB-02.PRT` |

### Классификация роли файла (для оснастки/заготовки) — по `STRATEGY_PLM.md` §2.3/§2.4а
```
ASSEM_MFG            → CAM-процесс (обработка). Состава изделия НЕТ (220 из 245 сборок — ЧПУ)
ASSEMBLY             → обычная сборка (состав = bom_component)
Base_Part / _z       → заготовка (связь с мастер-моделью)
_otl                 → отливка
SolidPersistTable    → ⚠️ НЕ признак сборки: встречается и в .prt (ловушка)
```
**Ловушка:** `SolidPersistTable`/`NeuAsmSld` есть и в `.prt`, и в `.asm` — тип определять **по заголовку**.

### ⚠️ «Правда» из чужого HANDOVER требует проверки
`creo_reverse_engineering\HANDOVER_CURRENT.md:12` говорит «RESOLVED: THE WALL», но речь про **мок-генератор**
(`forcing the mock generator`) — это **синтетика**, не живые файлы. Оркестратор — «CONCEPTUALLY ready,
pending integration». **Брать оттуда словари и правила, не код «как работает».**

## РУЧНОЙ ПРОГОН НА `Z:` И МИГРАЦИЯ СХЕМЫ (21.12.2026, слово владельца)

- Скан сетевой базы узла — только с явного флага: `PLM_ALLOW_NETWORK_DB=1` (дом флага —
  `engine.py`, `PLM_ALLOW_Z` — синоним) или ключ настроек `allow_network_db` (V259). Флаг должен
  быть выставлен **до** записи в базу. Команды (путь владельца; шара агентами не трогается —
  `Powershell\SKILL_powershell_plm_reader_sync.md`):
  ```powershell
  # 1) схема: база узла была v7, код ждёт SCHEMA_VERSION=12 — иначе скан падает
  #    (crash\SKILL_crash_plm_network_db_schema_v7.md)
  python plm_database.py migrate --db "Z:\PTC\CREO-START\plm_reader\db\plm_reader.db"
  # 2) скан по гейту
  $env:PLM_ALLOW_NETWORK_DB = "1"
  ```
- Тест гейта/миграции без выхода на `Z:`: `tests/test_scheduler_v259.py` — прогон по одному
  (скрипт-тесты с `sys.exit`, §6.9 `SKILL_creo_plmreader.md`): фильтр `Z:`/`D:`, флаг до записи,
  миграция `7→12`, колонка `health.regen_state`.
- Грабли: `import sys` внутри ветки функции делает `sys` локальным во всей функции — scan-задача
  планировщика падала с `UnboundLocalError` (исправлено V259); `mirror_full_only=True` ⇒ зеркало
  `Y:` обновляется только после ПОЛНОГО скана, для ночного `normal` нужна `false` или `mode=full`.
