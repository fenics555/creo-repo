# SKILL_creo_plmreader (reference)

> Нарезка F-3 (проход 4, 27.12.2026): main [SKILL_creo_plmreader.md](../SKILL_creo_plmreader.md) — оглавление и якоря; сюда перенесено дословно: §7–§11.

## §7. ПЛАН ПЕРЕХОДА (этапы)

| # | Этап | Статус |
|---|---|---|
| **0** | **Этот скилл** — знание из кода → в дом | ✅ **сделан** |
| **1** | **ЗАМЕР** (20–50 файлов, базовая точка: сек/файл) | 🔴 следующий |
| **2** | **`scanner_new.py`** — 1 чтение + 1 проход + ящики | 🔴 |
| **3** | **Сравнение** с базовой точкой (цифры победы) | 🔴 |
| **4** | **Утвердить схему** (список таблиц) | 🔴 |
| **5** | **Переключение** (новый сканер = основной) | 🔴 |
| **6** | **`engine.py` худеет** — по функции за раз → удаление | 🔴 |
| **7** | **Database** (`plm_database.py`) | 🔴 |
| **8** | **Построитель** (CONNECTION → GRAPH) | 🔴 |

**Ожидаемый выигрыш:** 30–45 проходов → 1–3 (**ускорение 3–5×**, честная оценка, не 10×).

---

## §8. ЧТО ЧИТАТЬ (маршрут для следующей ноги)

1. **Этот скилл** (архитектура + знания + грабли).
2. `tools\plm_reader\STRATEGY_PLM.md` **§0.0** (полная архитектура и план).
3. `tools\plm_reader\README.md` (окно + правила обновления).
4. `tools\plm_reader\STATE.md` (живое состояние).
5. **Эстафета:** `D:\AI\ЭСТАФЕТЫ\PLN_reaser_28.10.md`.
6. **Скиллы формата:** `Creo\READ\SKILL_creo_dim_nominal.md` · `SKILL_creo_feattype_dict.md` ·
   `SKILL_creo_internal_props.md` · `SKILL_creo_read_mass_double.md` · `SKILL_creo_scanner_engine.md`.
7. **ЗАКОН:** `Powershell\SKILL_powershell_plm_reader_sync.md` — **шару `Z:` не трогать**.

### 6.8. 🔴 ПОДНИМАТЬ ВЕРСИЮ ПРИ ЛЮБОМ ИЗМЕНЕНИИ КОДА! (30.10.2026)

**ЖИВОЙ БАГ:** после 8 скиллов + сканера + Database **забыл поднять `APP_VERSION`**
⇒ на шаре «**обновлений нет (версия V140)**» (сравнение V140 == V140).

**ПРАВИЛО (обязательное после ЛЮБОГО изменения кода):**
```
1. `plm_reader.py`: APP_VERSION = "V141"  (поднять!)
2. `python make_version_json.py`  (пересчитать хеши 22 файлов)
3. ВОССТАНОВИТЬ `notes` в version.json (скрипт их СТИРАЕТ!)
4. git commit + push
```

**Проверка:** `git show HEAD:agent/plm_reader/version.json | Select-String version`
⇒ должна быть НОВАЯ версия (не та, что была).

**ГРАБЛЯ:** `make_version_json.py` **стирает `notes`** — восстанавливать вручную!

## §9. RELEASE-ЧЕКЛИСТ V228 (09.12.2026)

Порядок обязателен; **все `migrate/check` — с `--db`**, иначе `_arg_db()` уйдёт на активную шару (`Z:`):

1. `python plm_database.py schema --db D:\AI\tools\plm_reader\db\plm_reader.db` → `7/7 OK`.
2. `python plm_database.py migrate --db <локальная>` → бэкап `backup\pre_migrate_*_v6.db`; `6→7`.
3. `python plm_database.py check --full --db <локальная>` → легаси-шум (`snapshots.pdata`) допустим,
   `SCHEMA_VERSION`/MISSING_TABLE — блокер.
4. `python plm_database.py selftest` → **SELFTEST OK** (эталон = 33 таблицы; hardcoded 31 исправлен).
5. `python tests\test_schema_parity.py` → **33/33**; `python tests\*.py` (26) — **по одному** (с `-s`),
   0 провалов; совместный прогон ломается на модульном `sys.exit` — см. §6.9.
6. `python smoke_plm_reader.py` → **SMOKE OK** (33 core tables; FTS5 shadow `plm_search*` исключаются;
   миграция `v3→v7`).
7. `python dev\smoke_plm_nav.py` → **SMOKE OK** (`tops/facets/search/children/bom/occurrences/variants/
   revisions/docx/compare`; `schema_expected=7`).
8. `python make_version_json.py "<notes>"` → `python make_version_json.py --verify`:
    `version=V243`, `schema_version=10`, `tool.json.version == APP_VERSION` (поле `version` в `tool.json`
    синхронизируется из `APP_VERSION` в `make_version_json.py`, вручную не правится), 52 files
    (витрина `ui/plm/*` входит в манифест с V243).
9. Релизный гейт `D:\AI\tools\agent\dev\bridge_check.py` (pre-push) + `git push`; `Z:` и `sync_to_share.ps1` не трогать.

**Схема 7:** `occurrences(parent,child,instance_path,refset,load_state,qty,transform,source)`;
`graph_edges/nodes.status/system/confidence`; `plm_search` FTS5 — **не входит в `plm_database.SCHEMA`**
(виртуальная), поэтому `check` её не аудирует; smoke отфильтровывает shadow-таблицы.
**Миграция без `--db` — запрещена.**

---

## §10. ПОЛНЫЙ ГРАФ СВЯЗЕЙ — ТОЧНЫЕ ФОРМУЛЫ (перенесено из `Python\SKILL_python_plm_reader_commands.md`, 19.12.2026, слово владельца)

**Источник кода:** `D:\AI\tools\agent\creo_reverse_engineering\src\creo_links_new.py` (13 699 б, правка 23.10.2026) + эталон `EXAMPLES_CONNECTIONS.md` (Gold Standard, 2 живых примера) + `test_case_170meta_links.md`.

**ШЕСТЬ типов связей (не четыре!):**
| Тип связи | Формула поиска (живой код) | Что находит |
|---|---|---|
| `mfg_fixture_for` | `re.match(r'^\d+X\d+-\w+$', s)` | **ОСНАСТКА** (`10X1-D12`) — ⚠️ НЕ по `PSB`! |
| `mfg_tool_for` | `re.match(r'^T\d{3,4}$', s)` или `SVERLO\|FREZA\|GRAVER` | инструмент (`T0010`, `T0021`) |
| `mfg_operation_of` | `CHERN\|CHIST\|SV\|FR\|FASKA\|RASTOCHKA\|CENTROVKA\|DISKOVAYA\|STEP` | операции ЧПУ |
| `mfg_machine_for` | `re.match(r'^(MACH\|CNC\|MACHINE)\w*$', u)` | станок |
| `bom_component` | имена `.PRT/.ASM` из `SolidPersistTable`/`Comp_Data` **минус BLACKLIST** | детали сборки |
| `inherit_from_master` | токены `BASE_PART` / `GENERIC` в `LargeText` | заготовка → мастер-модель |

**🔴 BLACKLIST (стр. 53–57, обязателен):** `trf_arr, plcm_revnum, next_prop, merge_info_ptr, pre_roll_back, post_roll_back, post_regen, parchild_table, copy_info_ptr, embed_info_ptr, copy_info, embed_info, trf_arr_ptr, plcm_revnum_ptr` — внутренние поля Creo, не компоненты; **без фильтра связи врут**.

**Эндианизм (стр. 60, одна точка правды):** `endian = '>' if b"MACH SUN_SunOS" in raw[:1024] else '<'` — Big-Endian = сборки ЧПУ с SunOS; иначе `struct.error` при чтении подач/усадок.

**Параметры (стр. 205–226, маркер + окно 128 байт):** `PTC_SHRINKAGE_FACTOR` → усадка (0.9 < val < 1.1); `PTC_MASS/PTC_VOLUME/PTC_DENSITY` (1e-6 < |val| < 1e6).

**Формат выхода (обязательный):** `{"source","target","type","metadata":{"parameter_name":1.012,"method":"binary_unpack"}}`.

**Эталонные примеры:** `23-171gr1-meta.asm.1 --[bom_component]--> DF-23-171 (PART)`; `23-171gr1-meta.asm.1 --[inherit_from_master]--> 171-otlivka.prt.1 (PART_Z / BLANK)`.

**Приёмка графа:** SUCCESS = найдены ВСЕ типы (bom/inherit/tool/operation/fixture); FAIL(0 edges) → эндианизм и TOC; FAIL(тип) → сигнатуры заголовка `#UGC:2`, НЕ секции (`SolidPersistTable` есть и в `.prt`!); FAIL(инструмент без операции) → паттерны в `LargeText`.

**🔴 Живой замер 23.10.2026 (170meta+171meta, только чтение):** папок 206+109 файлов; уникальных моделей 105; с `.asm` 51; со структурой 47; кандидатов 218; заголовки: ASSEM_MFG 24 · ASSEMBLY 8 · **ASSEMBLY/CAST 2** (третий тип заголовка = отливка).

---

## §11. ДВА КЛАССА ПРОИЗВОДСТВА: ЛИТЬЁ vs МЕХООБРАБОТКА (перенесено из `Python\SKILL_python_plm_reader_commands.md`, 19.12.2026)

**Правило:** прежде чем строить цепочку — определи КЛАСС; один набор формул не покрывает оба.

| Признак в файлах | **ЛИТЬЁ** (170meta/171meta, `000_5 401-LIT-MO`) | **МЕХООБРАБОТКА** (ЦТКД Электон, `001_15 ЦТКД`) |
|---|---|---|
| `MERGE_BASE_PART` (наследование) | ✅ есть | ❌ **0 файлов** |
| `PTC_SHRINKAGE_FACTOR` (усадка) | ✅ есть | ❌ **0 файлов** |
| Мастер-модели (`*-MASTER`) | ✅ есть | ❌ **0** |
| Отливки (`*-OTLIVKA`) | ✅ есть | ❌ **0** |
| **Приспособления** | по общему префиксу имени | ✅ отдельная папка `CTKD-PSB-*`, 175 файлов |
| Обработок ЧПУ (`ASSEM_MFG`) | 24 из 34 | **99 из 113** |
| Инструмент/приспособление в составе | `INLBS_MFG_NC`/`T00xx` | ✅ `INLBS_MFG_NC` — 11 из 60 |

**Вывод:** для литья — цепочка `деталь → отливка → мастер-модель → знаки/ящики → обработка` (`Creo\READ\SKILL_creo_read_core.md` §8.6). Для мехобработки ЦТКД — цепочка `деталь → обработка ЧПУ → ПРИСПОСОБЛЕНИЕ → инструмент` (формула `компонент id`).

**Живой замер ЦТКД** (`Z:\PTC\Work\001_15 ЦТКД Электон`, только чтение): 648 файлов / 89 папок; `.prt` 208 · `.asm` 113 · `.drw` 81 · `.tph` 22 · `.mfg` 1; заголовки ASSEM_MFG 99 · ASSEMBLY 14; маркеры (скан 60 файлов): ASSEM_MFG 17, `INLBS_MFG_NC` 11, `SBORKA_MFG` 11, `MERGE_BASE_PART` 0, HAAS 0, `PTC_SHRINKAGE_FACTOR` 0.

**Правило комплектности:** деталь + сборка + чертёж + заготовка(`_z`) + обработка(`-mfg-`) лежат **в одной папке** и различаются **суффиксом имени**, а не папкой.

**Цепочка литья (проверено §8.63):** `171META-1-02-ЯЩИК-НИЗ-SB` → оснастка `-КАМЕРА/-ЛИТНИК/-ПЛИТА`; `1013-AZ-1` (MFG) → состав `23-1013GRI-1`, оснастка `1013-AZ-2`. Реализующие функции в движке: `engine.role_of(model)`, `engine.mfg_models(model)`, `engine.role_bases(model)`; `_hash_like()` отсекает внутренние hex-коды.

**⚠️ Ограничение:** у части литых деталей в файле только внутренний код — имя отливки не восстановить (пометка в дереве); оснастка «по имени» работает через общий префикс.

**Правило владельца по данным:** CL-траектории (`.tph`) в ПЛМ не собираем — берём только операции / переходы / инструмент.

## БОЕВАЯ БАЗА И САЙТ — ЗАМЕРЫ 22.12.2026 (dir=SITE_3D_FROM_PLM)
БД боевого узла: `Z:\PTC\CREO-START\plm_reader\db\plm_reader.db` (6.8 ГБ, пишется сканером узла; читать только `mode=ro`).
- **`mesh_blobs` = 1003 записи, ВСЕ `source=sketch`, `n_faces=0`**, размеры 45–2510 Б, максимум 208 вершин.
  Готового 3D в базе НЕТ: `store_scan_mesh()` строит без Creo (набросок bbox), precise-сборки в базу не пишутся.
- **`occurrences.transform` пуст во всех 30212 строках** (`source=links`) — матрицы положений в базе не собираются.
- **Цвета** в БД не хранятся; они появляются только в VRML-экспорте (`mesh_builder` → S3D2/S3D3).
- **Мост «модель ↔ шифр каталога» — параметр `CATALOG_NUMBER`**: 2294 строки / 1775 моделей,
  покрытие каталога 248/253 (98%); пример `AL-41-174_5-V2 → DF-401-039`, `DF-AL-08 → DF-401-019`.
  Параметра `КАТАЛОЖНЫЙ_ШИФР` в базе нет (в Plan.md пульта — устаревшее имя); `ШИФР` — только 2 записи

### КАТАЛОЖНЫЕ ПАРАМЕТРЫ СБОРКИ — ПРАВИЛО АВТОМАТИЧЕСКИХ КАРТОЧЕК (слово владельца 22.12.2026)
- Каждая сборка, **подготовленная к каталогу**, обязана иметь внутренние параметры:
  `CATALOG_NUMBER` (шифр), `КАТАЛОЖНОЕ_НАИМЕНОВАНИЕ` (+`1`,`2` — RU-наименование и уточнения),
  `CATALOG_NAME` (+`1`,`2` — EN). Карточка товара и основная подпапка изделия берут шифр **только** из `CATALOG_NUMBER`.
- Живой аудит 253 изделий (22.12.2026, `mode=ro`): **246/253** имеют `CATALOG_NUMBER` + RU + EN (100 % среди имеющих номер).
  Нет номера у 7: `DF-401-044`, `P-P-DF-401-001…004`, `MPL-401-003`, `PPL-401-050` — их выводить отдельным списком
  «подготовить к каталогу» (не генерировать карточку/3D, пока параметры не заведены).
- Скрипт аудита: `D:\AI\tmp\catalog_params\audit2.py`, отчёт `report.json` (там же); проверять после каждого скана узла.
- **Ревизии важнее дат:** для 3D/карточки брать **максимальную существующую версию** `<модель>.asm.N` (не `rows[0]`), но саму карточку
  сверять по заводу: если модель новее заводского PNG — картинка устарела. Живой замер 22.12.2026 (`revision_gap.py`):
  **150 из 253** моделей новее своих `*-jpeg*.png` (пример: DF-401-054 `al-138-tg_001...` 29.09.26 против PNG 25.03.26),
  совпадают/старше — 95, без PNG — 1, без `.asm` — 3. Расхождение 3D↔карточка (случай DF-401-056) объясняется этим:
  сайт показывает заводской рендер старой ревизии, а S3D4 построен из текущей. Лечение — перерендер PNG из текущей ревизии
  (или фиксация «ревизия карточки»), а не подмена 3D..
- **Превью `media`**: 31478 jpg (средний 28 КБ) — готовые картинки для ленивых миниатюр.
- **Разнесёнка (S3D4)**: только `explode_collect.py` через CREOSON `view:list_exploded`; CREOSON-папка
  лежит в `D:\PTC\CREO-LOCAL-SETUP\creoson`, но в автозапуске убран (CREO-START.bat:92-102), порт 8080 не слушает.
- **Точный меш**: `mesh_builder.build(path, precise=True)` → `creo_export.bat vrml` при **живом Creo**
  (скрытый старт — `Creo\INFRA\SKILL_creo_creostart_fleet.md`; ошибки — `Creo\API\SKILL_creo_jlink_direct.md`).
  Сборка в VRML печёт положения (Transform+Inline) и цвета материалов; один `.asm` без компонентов не экспортируется.
- **Сайт/пульт** (`Z:\...\000_АВТОМАТИЗАЦИЯ\catalog_3d_sync.py`, порт 8770): `scan()` только ищет первый `*.s3d`
  в папке изделия; генерации в пульте нет. На 22.12.2026: 253 изделия, `.s3d` у 7 (S3D4, 60–125 КБ),
  отправлен на сайт 1 (`DF-401-002`, product_id 646).

### Рабочий путь VRML→S3D (живой прогон 22.12.2026, 23-1017GRI)
- Creo: `parametric.exe -g:no_graphics -i:rpc_input`, **start-in `Z:\PTC\CREO-START\START-STD`**
  (в кэше `config.pro` вычищены `Z:`-строки = search paths; иначе компоненты не находятся).
- `creo_export.bat vrml "…\23-1017gri.asm" <out>` даёт 11 VRML деталей (25 534–130 789 Б, IFS 8–86,
  `Appearance` у цветных) + `23-1017gri_asm.wrl` 9 885 Б с **20 `Inline`** (геометрия только в деталях).
- `mesh_builder.parse_wrl(asm_text, base_dir=<out>)` разворачивает `Inline` + `Transform` и даёт
  **verts 6722 / faces 13162 / colors 13162** — точно как эталон `DF-401-002.s3d` (S3D4, 125 143 Б);
  `mesh_codec.encode` → **S3D2 102 832 Б**. Ориентация/состояния в объединённом S3D2 не пишутся.
- Состояния (`KATALOG`) — только через `pfcAssembly.ExplodedState.Activate` (J-Link) или CREOSON
  `view:list_exploded` (`explode_collect.py`); просмотрщики выбирают `KATALOG`/`КАТАЛОГ`, иначе `base`/«ПО УМОЛЧАНИЮ».
- Грабля 22.12.2026: скачанный `.prt` может быть **datum-only** (фичи AXES/PLANES, body surfaces=0) —
  STEP/VRML такого файла пуст правомерно; сборку надо строить из `.asm` с полным набором компонентов.

### S3D4 ЧИСТЫМ J-LINK, БЕЗ CREOSON (слово владельца 22.12.2026)
> **ПРАВИЛО ДОМА:** работать через CREOSON **нежелательно** — это обёртка над J-Link, лишняя зависимость и точка отказа.
> Любые операции со сборкой (состояния, разнесёнка, трансформы, S3D4) выполнять чистым J-Link (`pfcasync.jar`);
> код CREOSON (`view:*`, `connection:*`, `explode_collect.py` в старом виде) в новых задачах не применять.
- **CREOSON не использовать нигде.** Ранее `explode_collect.py` собирал S3D4 через CREOSON — зависимость снимается:
  конвейер `creo_export.bat inst` (дамп `#STATE/#INST/TF1` по состояниям) + `creo_export.bat vrml` по каждому
  состоянию + `mesh_builder.build_from_live` + `mesh_codec.encode`. Детали см. `Creo\API\SKILL_creo_jlink_direct.md`
  §«Конвейер S3D4 без CREOSON» (живые замеры 23-1017GRI и P-527-TG-1F).
- `ExplodedState.Activate()` в Creo 13 доступен через J-Link (старый комментарий в `explode_collect.py:6` устарел);
  `GetIsExploded()` после Activate может быть false — это норма, трансформы компонентов уже переставлены.
- В `mesh_blobs` S3D4 ещё не записан (этап пакета 22.12.2026); грани/инстансы/состояния живут в файлах `.s3d`
  в папках каталога (`*.s3d.pre_jlink` — бэкапы старых файлов).