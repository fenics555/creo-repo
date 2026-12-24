---
name: CHARGE_START
system: ЗНАНИЯ
description: Use when: стартовый набор знаний Creo/CREOSON — полные тексты главных скиллов (уже в промпте агента)
when: стартовый набор, Creo, CREOSON, с чего начать задачу, индекс Creo
date: 10.12.2026 08:11
---

# СТАРТОВЫЙ НАБОР ЗНАНИЙ (читать сразу, это в промпте агента)

**Собрано:** 10.12.2026 08:11
Порядок чтения: индекс Creo → индекс CREOSON → рутина CREOSON → природа модели → общая карта скиллов.



===== Creo\SKILL_creo_index.md =====
> **ВАЖНО ПЕРЕД КОДОМ:** При написании или правке парсеров > 5 КБ сначала прочитай D:\AI\repo\CORE\SKILL_core_edit_gotchas.md (9  сборка через части и copy /b, запрет old_text > 6 КБ).

---
name: creo-index
system: INDEX
description: Use when: задача с темой Creo
when: creo, creoson, parametric, assembly, part, drawing
date: 22.09.2026
---

ЧТО ЗДЕСЬ: см. раздел «СТРУКТУРА И КАРТА СКИЛЛОВ» ниже — 8 подразделов (API, DOCS, CREOSON, COPY, STANDARDS, RELATIONS, DAVYDOVKA, INFRA).
КОГДА ОТКРЫВАТЬ: теги [CREO], [PARAMETRIC]
КОГДА ПИСАТЬ: CRASH триггеры: SKILL_creo_creoson_probe_method, Ошибки\ERR_creoson_write_ops.md, D:\AI\repo\crash\SKILL_crash_creo-text-not-binary.md (ПОВТОРЫ 11 — искать по ТЕКСТУ заголовка `#UGC:2`, не по байтам-сигнатурам)
универсальный закон — D:\AI\repo\IDE\SKILL_ide_noga_health.md, специфика среды — в адаптерах

## ⚠️ ЗОНЫ РАБОТЫ С ФАЙЛАМИ (слово владельца, 03.10.2026) — ПЕРВОЕ, ЧТО ЧИТАТЬ
* **`D:\AI\PROBA` — можно ВСЁ** (создавать, переименовывать, удалять, пробовать, запускать Creo).
* **`Z:\PTC` — ТОЛЬКО ЧТЕНИЕ** (читать, сканировать, измерять, отчёты). Запись, ПУРГЕ, экспорт в папку
  склада, правка `config.pro`, запуск Creo с cwd на `Z:` — запрещены.
* Все пробы/опыты с Creo — **только в `PROBA`**, копия модели — под **уникальным именем**.
* Подробности: `Creo\READ\SKILL_creo_read_core.md` §0.

## 📌 СОСТОЯНИЕ НА 03.10.2026 (живая проверка, не пересказ)
* Инструмент чтения «в лоб» — `D:\AI\tools\agent\plm_reader\`, версия **V121** (26.10.2026; `PARSER_TAG="p23"`),
  база — `db\plm_reader_<дата>.db`. Дорожная карта инструмента и канон дома (переносимость, автообновление
  через GitHub, правило дисков) — `D:\AI\tools\agent\plm_reader\STRATEGY_PLM.md`
  (читается свежайший), настройки — `settings\settings.json`. Creo не нужен.
* Разбор чтения **деталь / сборка / чертёж** и список открытых долгов: `Creo\READ\SKILL_creo_read_core.md` §8.85–8.86.
* Проба чтения (живая, `PROBA`): деталь — материал/объём/роль/история; сборка — объём/история
  (параметры сборок **не читаются**, 0 %); чертёж — история (объём/обозначение **0 %** — законно).


РАЗРЕШЕНИЕ ВЛАДЕЛЬЦА (02.10.2026): CREOSON **не поднимается автоматически** (CTL его выключил
из автозапуска 23.09.2026 — он нужен только блокам на `creo_call` и поднимается по требованию),
**но по слову владельца запускается свободно**: «если нужен креосон — запускайте».
Не считай его «мёртвым» и не поднимай без надобности: инструменты класса Р (`orphan_scan`,
`config_audit`, `copy`) работают без него, он нужен только живым блокам Creo.

## ГЛАВНОЕ ОТКРЫТИЕ (22.09.2026): один `pfc*` — много каналов; CREOSON = обёртка
Управлять Creo можно **НАПРЯМУЮ, без CREOSON**:
- **Creo.JS** — JS во встроенном браузере Creo (этим идёт Давыдовка);
- **JLINK / Object TOOLKIT Java** — своя Java-программа на `com.ptc.pfc.*` (классы в `pfcasync.jar`)
  сама стартует/подключается к Creo (синхронно/асинхронно);
- **Object TOOLKIT C++ / Pro/TOOLKIT** — нативная DLL внутри процесса Creo (`protk.dat`);
- **VB API**, **Web.Link** — родственные каналы.
**CREOSON = JSON-сервер ПОВЕРХ JLINK**: `creoson-core-3.0.1.jar` = 268 классов
`com.simplifiedlogic.nitro.jlink`, а `com/ptc/pfc` в нём **0**; сами `pfc*` — в `pfcasync.jar`
(1873 класса). Разбор и пробы — `SKILL_creo_api_ecosystem.md`.
**Давыдовка** идёт каналом **Creo.JS** (мост `creojs.js` + серверные `*.creojs`) + свой
Python-сервер на 8000 (не CREOSON и не JLINK) — `SKILL_creo_davydovka_creoson_map.md`.

## ПОДРАЗДЕЛЫ И КАРТА СКИЛЛОВ
| Подраздел | Что внутри |
|---|---|
| **`READ\`** |**чтение и правка файлов «в лоб» по частям** (03.10.2026): `SKILL_creo_read_core` (ядро формата), `_part`, `_asm`, `_drw`, `_mfg`, `_family` (семейства + библиотека `Libraries`), `_meta_records` (мета-записи e1 f1), `_feat` (операции построения), `SKILL_creo_write_raw` (правка в лоб), `SKILL_creo_new_file` (создание файла — подготовка); карта — `READ\_INDEX.md`. Вход: `Creo\READ\SKILL_creo_read_core.md` (исторический конспект 1910 строк, номера §)
* **`SKILL_creo_read_feat.md`** — декодирование графа фич, истории и габаритов (Bounding Box).|

### 🔴🔴 ДЕРЕВО ПОСТРОЕНИЯ И РАЗМЕРЫ — ЧИТАЙ ЭТО ПЕРВЫМ (28.10.2026)

**Порядок:** `READ\SKILL_creo_tree_jlink_etalon.md` → `READ\SKILL_creo_read_feature_types.md`
→ `READ\SKILL_creo_feature_tree.md` → `READ\SKILL_creo_feat_defs_deep_dive.md`
→ `Creo\READ\SKILL_creo_bit_level_anatomy.md`. **Только потом лезть в байты** (грабля §86).

- **`READ\SKILL_creo_tree_jlink_etalon.md`** (новый, 28.10.2026) — **ЭТАЛОН из живого Creo**:
  `D:\AI\tools\agent\creo_export\tree_probe.bat` даёт `#FEAT <n> <feat_id> TYPE_<код> <имя>`,
  `#DIM feat=… sym=dN dimid=… val=…`, `#PARAM`. Живые эталоны: `g22033` — **9 элементов/8 размеров**,
  `ctkd_015_23_001` — **19/40**. Грабли: Creo не запущен → `XToolkitNotFound`; имя с версией →
  `XUnknownModelExtension` (подавать `x.prt`); enum `FeatureType` — номер через `getValue()`.
- **`READ\SKILL_creo_read_feature_types.md`** — типы фич: в Creo 13 **русские имена** (`ВЫТЯГИВАНИЕ` 9,
  `СКРУГЛЕНИЕ` 4, `ВРАЩЕНИЕ` 1, `ОПОРНАЯ ПЛОСКОСТЬ` 31), английские коды (`cutextrude`) — **0**.
- **`READ\SKILL_creo_feat_defs_deep_dive.md`** — 🔴 делимитер `FB E3 F7 80` **ОПРОВЕРГНУТ**
  (97 частей против 19 элементов) — `split` по нему НЕ режет фичи.
- **`Creo\READ\SKILL_creo_bit_level_anatomy.md`** — «**KEYS OVER WINDOWS**»: искать КЛЮЧИ
  (`type\0`, `ref_id\0`, `sub_feat_id\0`), а не окна.
| `API\` | `SKILL_creo_creojs_api.md` (Creo.JS/`pfc*`), `SKILL_creo_api_ecosystem.md` (каналы: OTK/JLINK/VB/Web.Link/CREOSON) |
| `DOCS\` | `SKILL_creo_docs_map.md` (где хелпы/PDF/API-руководства в `D:\PTC\CREO12`) |
| `CREOSON\` | `SKILL_creo_creoson_workflow.md` (цикл, переключение папок), `SKILL_creo_creoson_complete.md` (карта API), `SKILL_creo_creoson_sessions_workdirs.md` (сессии/папки), `SKILL_creo_commands.md` (подбор команды), `SKILL_creo_creoson_write_rules.md` (пишущие), `SKILL_creo_creoson_rename_mechanism.md` (rename), `SKILL_creo_creoson_probe_method.md` (пробы), `SKILL_creoson_inbox_deepseek.md` (долги темы) |
| `COPY\` | `SKILL_creo_copy_assembly_project.md` (умная копия проекта), `SKILL_creo_copy_rename.md` (методика копии/переименования) |
| `STANDARDS\` | `SKILL_creo_company.md`, `SKILL_creo_company_config.md`, `SKILL_creo_naming_spec.md`, `SKILL_creo_drawings_eskd.md`, `SKILL_creo_templates.md`, `SKILL_creo_model_nature.md` (природа модели: деталь/сборка/производство), `SKILL_creo_parameters_guide.md`, `SKILL_creo_reference_limits.md`, `SKILL_creo_cards.md` |
| `RELATIONS\` | `SKILL_creo_relations.md`, `SKILL_creo_relations_constitution.md`, `SKILL_creo_relations_basics.md`, `SKILL_creo_relations_examples.md`, `SKILL_creo_curves_from_equation.md`, `SKILL_creo_curves_examples.md`, `SKILL_creo_spring_compression_generator.md`, `SKILL_creo_spring_tension_master.md` |

## 🔴🔴 ДОГМЫ CREO (читать ПЕРВЫМИ — закон владельца)

| Догма | Файл | Суть |
|---|---|---|
| **CREO — ТОЧНАЯ ПРОГРАММА, НИЧЕГО НЕ ОКРУГЛЯЕТ** | `Creo\SKILL_creo_grabli.md` **§165** (**critical**) | «Creo — точная программа, и ничего там не округляется» (владелец, 30.10.2026). **ЗАПРЕЩЕНО:** «обрезано/округлено до N знаков» · считать `27.1953` и `27.19` одним размером (**дельта 0.0053** ⇒ РАЗНЫЕ) · приводить к сетке (`1/64`·`0.390625`·`25/128`) · «разные ревизии → разные номиналы» без точного расчёта. **ЗАМЕР:** `f32(54.3906)` = **54.39059829711914** ≠ `54.390625` (разница **2.5e-05**) ⇒ округления нет. Читать значение **как есть**, сравнивать **точно** |
| **🔴 МАССА/ОБЪЁМ/ПЛОЩАДЬ ЧИТАЮТСЯ ИЗ ФАЙЛА — ПЛМ НЕ СЧИТАЕТ** | `Creo\SKILL_creo_grabli.md` **§167** (**critical**) | «Creo также считает со своими параметрами и объёмы, и массу… **ПЛМ не считает, а только СЧИТЫВАЕТ. Все параметры масс уже известны. В ПЛМ читаем ИЗ ФАЙЛА!**» (владелец). **ЗАМЕР:** `@0xC0B9 e3 32 [28] 98 00 e2 97 25 29 9f` → lead=0x3F → **0.0234408764602364** = **точно J-Link** ✅. **ФОРМАТ:** `e3 32 [тип] [7 БАЙТ] f1` (7 байт = double без старшего; восстанавливать по плотности металла). Формат дома: `READ\SKILL_creo_read_mass_double.md` (проверен **6/6** + 486 моделей). **§166 ОТМЕНЁН в этой части** |
| **🏆 ЧЕРТЁЖ `.drw`: связь с моделью + вложенные копии** | `Creo\SKILL_creo_grabli.md` **§168** | `.drw.1` = **11 853** (`.dxf` 131 · `.dwg` **53** — Creo не пишет). Шапка: `CMNM` (имя) · `REVS` · `MACH` · `UOBJ_ID` · `DBID`. **Связь:** `#Dwg_Models → model_names → "BESEDKA-000-SB.ASM"` (текст!). Карта TOC **читаема текстом**. **🔥 Вложенные копии:** `#AllFeatur` · `#BasFullData` · `#DwgData` идут **×3** (`IntPrt0` · `IntPrt18`). ⚠️ Своей массы в `.drw` **нет** — законно |
| **🏆 ИСТОРИЯ В ЧЕРТЕЖЕ `.drw` — ЧИТАЕТСЯ ПО КАНОНУ** | `Creo\SKILL_creo_grabli.md` **§169** | `typed_data(MdlStored)` @0x833C: **`user_name`** (`"USER"`) · **`modif_time`** (`tm_sec·min·hour·mday·mon·year−1900` ⇒ **UTC**) · **`rev_string`** (`"37"`) · **`comment`** (UTF-8 «Наименование компьютера: 'frezer-4'») · **`Proe_version`** (`"Creo 9.0.1.0"`) · `uobj_id`/`rec_uobj_id`/`gcd_uid`. **Хронология:** `e1 f6 e1 <LOGIN> 00 e2 <6 байт UTC>` (десятки записей). **ДВА счётчика:** `rev_string` (человеческая) ≠ `revnum` (внутренний). **История ×3:** чертёж + `IntPrt0` + `IntPrt18` |
| **🏆 МАССОВЫЙ СБОР ПЛМ «В ЛОБ»: МАССА + ИСТОРИЯ — РАБОЧИЙ КОНВЕЙЕР** | `Creo\SKILL_creo_grabli.md` **§170** | Полный проход **70 615 файлов** за **1 049.5 с (17.5 мин)**, только чтение Z:. **`.prt` 19 899 → с МАССОЙ 19 229 (96.6%)** (плотности 6.009..9.49, среднее **7.843** = сталь/чугун/бронза). **`.drw` 12 363 → с ИСТОРИЕЙ 8 707 (70.4%)**. **Версии Creo:** 6.0:2274 · Creo 8.0.1.0:1312 · 9.0.1.0:1095 · 4.0:991 · 10.0.2.0:855 · 11.0.2.0:814 · 3.0:639. **База:** `params` += MASS/PRO_MP_VOLUME/PRO_MP_DENSITY **19 229** (+57 687) · `history` += **17 273** (.drw, 1 860 файлов, `first`/`last`) · чистка `history.creo` мусор **8 358 → 0**. **Бэкап:** `db\backup\plm_reader_20261030_pre_mass.db`. **ВЫВОД:** всё уже посчитано Creo — ПЛМ только СЧИТЫВАЕТ |
| **ВЫЧИСЛЯЕМОЕ (номинал) — искать по ИМЕНАМ ПОЛЕЙ** | `Creo\SKILL_creo_grabli.md` **§163/§164** | `dim_array` в `#BasFullData`: `value`·`bck_value`·`nominal_value` = **КОД** `2f 4a 00`; схема читается (`dim_type`·`feat_id`·`tol_type`·`digits`) |
| **ИМЕНА ЗАДАЁТ ЧЕЛОВЕК — СВЯЗЬ ВНУТРИ ФАЙЛА** | `Creo\SKILL_creo_grabli.md` **§95** (**critical**) | фильтр по виду имени запрещён; признак — только из структуры |
| **В СИСТЕМЕ УЧЁТА НЕ МОЖЕТ БЫТЬ ДВУХ ПРАВД** | `Creo\SKILL_creo_grabli.md` **§85** (**critical**) | настройки/база/скан/связи — одни |
| **ШАРУ `Z:` АГЕНТ НЕ ТРОГАЕТ** | `Creo\SKILL_creo_grabli.md` **§82** (**critical**) | ни в каком виде |

## 🔴🔴 НОГА 30.10.2026 (продолжение — приоритеты эстафеты закрыты) — ЗАКОН МЕТОДА + СВЯЗИ + ТИПЫ (ГЛАВНОЕ ЗА 4 ДНЯ)

| Тема | Где | Суть |
|---|---|---|
| **Грабли (General)** | `CORE\SKILL_core_grabli_general.md` | общие инженерные грабли агента |
| **Грабли PLM** | `Creo\PLM\SKILL_creo_plm_grabli.md` | грабли и догмы PLM Reader |
| **Грабли Creo** | `Creo\SKILL_creo_grabli.md` | грабли и открытия формата Creo |
| **🔴 КАРТ `#UGC_TOC` — ОТ 2 ДО 3 у каждого файла** | `Creo\SKILL_creo_grabli.md` **§152** | парсить РАЗДЕЛЬНО; адрес `< размера файла`; **ДЕДУП по (имя, offset)** — иначе `SldRegenRevInfo` считается дважды |
| **🏆 КОДЫ ТИПОВ ЭЛЕМЕНТОВ: `feat_defs_<N> − 910 = pfcFEATTYPE`** | `Creo\SKILL_creo_grabli.md` **§154/§156** | `911→HOLE` · `913→ROUND` · `916→CUT` · `923→DATUM_PLANE` · `927→DRAFT` · `1007→WORKCELL`. Типы = `911…1031`; `1232+` = **`id` записи**, НЕ тип (§157) |
| **🏆 НОМИНАЛ РАЗМЕРА ЧИТАЕТСЯ ИЗ ФАЙЛА — `2F B1 B2`** | `READ\SKILL_creo_dim_nominal.md` **+ §173** | Формат: в файле `2F <B1> <B2>` → double `40 <B1> <B2> 00 00 00 00 00` (B1<0x40 → lead 0x3F). **Подтверждено:** `2F 4A 00`=**52.0** (=J-Link `d9 val=52.0`) · 32.0 · 18.0 · 14.5 · 360.0 · 8.0 · **1.3975/224.75/381.0** (литейка). Секция `#BasFullData→dim_array`; **`feat_id` = привязка размера к элементу**; **`tol_class` = КВАЛИТЕТ**. Число ТОЧНОЕ (§165) |
| **🔥 ВНУТРЕННИЕ `PRO_MP_*` (42) + ОКНО «ПОСТРЕГЕНЕРАЦИИ»** | `READ\SKILL_creo_internal_props.md` **+ §174** | 42 внутренних параметра (MASS·VOLUME·AREA·DENSITY·COGX/Y/Z·CSYS·INERTIA_ORIGIN·IXX…IZZ·TRF_11…43·ALT_*) — **читаются из файла**. **ОКНО ПОСТРЕГЕНЕРАЦИИ найдено:** `chg_param_arr → feat_id·feat_type·name → old_state(p_val) → new_state(p_val)` = **ЧТО ИЗМЕНИЛОСЬ**. ⚠️ слов `relation`/`equation` в файле **0** — искать по `chg_param_arr`/`param_restr_entry` |
| **🏛️ PLM-РИДЕР: АРХИТЕКТУРА + ЗНАНИЯ + ГРАБЛИ (главный скилл темы)** | `Creo\PLM\SKILL_creo_plmreader.md` | **4 инструмента** (Database · SCANNER · CONNECTION · GRAPH, write-isolation) · **схема 33 таблицы (V228, occurrences/FTS5)** · **открытия Creo** (§65·§107·§167·§171·§173·§174) · **9 граблей** (G1–G9: «скан не работал» · health · 30–45 проходов) · **правила кода** (комментарии 2 вида · блоки `[ВРЕМЕННО]` · бесшовность GitHub) · **план перехода** (0–8: скилл → замер → scanner_new → сравнение → переключение → худение engine → Database → построитель) · **V228: release-чеклист §9** |
| **🏆 ЕДИНЫЙ СКАНЕР ДОМА `engine.py` — что читает/пишет** | `READ\SKILL_creo_scanner_engine.md` **+ §172** | `engine.py` (227 КБ) пишет **11 таблиц** за 1 чтение: snapshots · params · history · health · links · derived · props · family · folders · changes · meta + **превью**. Готовые функции: `scan_item` · `creo_params` · `family_of` · `creo_history` · **`creo_health`** (замер: `reg_status=102`→«требует регенерации»!) · `merge_base_parts` · `asm_components` · `save_media`. **ПРАВИЛО: новый канал = НОВАЯ ФУНКЦИЯ В ДВИЖКЕ, не отдельный скрипт** |
| **СЛОВАРЬ: `pfcFeature.h` (живой)** | `D:\PTC\CREO13\...\otk\otk_cpp\include\pfcFeature.h` | 20 038 Б, enum `pfcFeatureType` = 314 имён (FEATTYPE = 280). **Три шкалы:** API 0…279 · файл 911…1031 (−910) · `TYPENUM` Creo 10…100 |
| **НАЙДЕНО: связи и статус В ФАЙЛЕ (C API не нужен)** | `Creo\SKILL_creo_grabli.md` **§152** | `num_parents`/`parents_checksum` — в **`VisibGeom`** (литейка = **11 родителей**); `is_item_alive` = `01`; `ref_models_data` = ссылка (`e1`) |
| **ФОРМАТ ЧИСЕЛ: `F8 <len> <байты>` / `F4` / `F1`; `e1/e2/e3/f6` = ССЫЛКИ** | `Creo\SKILL_creo_grabli.md` **§155** | значение читать **ПЕРЕД** `E0` (`<знач> E0 <тип> <ИМЯ> 00`); `f8 14` = массив 14 байт (хеш) |
| **ТИП ФАЙЛА — В ЗАГОЛОВКЕ `#UGC:2`, НЕ в расширении** | `Creo\SKILL_creo_grabli.md` **§149** | `PART` · `PART/SKEL_MODEL` (скелетон) · `PART/BULK` («BLK») · `ASSEMBLY/ASSEM_MFG` · `MFG_TOOL_PATH` (`.tph`) · `INST_PART` (`.xpr`) · `DRAWING` |
| **`.tp` = `Pro/CLfile` — ЧИТАЕТСЯ ТЕКСТОМ** | `Creo\SKILL_creo_grabli.md` **§149** | `MFGNO` · `OPERATION NAME` · `NC SEQUENCE NAME` · `TOOL_TYPE` · `CUTTER DIAMETER` · `SPINDL RPM` · `FEDRAT` · `GOTO/CIRCLE` |
| **ТИПЫ ЭЛЕМЕНТОВ МАНУФАКТУРИНГА (19 блоков)** | `Creo\SKILL_creo_grabli.md` **§138–§144** | `DESCRIPTION` · `MACHINING_TIME` (читается!) · `SPINDLE_SPEED` · `CUTTER_DIAM` · `CUT_FEED` · `usage` · `TOOL_ID` |
| **`MACHINING_TIME` — ЧИТАЕТСЯ ИЗ ФАЙЛА** | `Creo\SKILL_creo_grabli.md` **§141** | `struct.unpack('>f', байты[1:5])` → минуты (2.63…3.50); 8 байт начинаются с `F7 40` = заголовок, не double |
| **АРХИВ ФАЗ 7–14 (журнал)** | `READ\ARCHIVE\FASY_7_14_29.10.2026.md` | вынесено из `SKILL_creo_tree_jlink_etalon.md` для читаемости; итоги — сводкой в конце скилла |
| **`cadmpeg` для Creo бесполезен** | `Creo\SKILL_creo_grabli.md` **§142** | Creo у него уровень `L1` (SolidWorks `L3`, Fusion `L5`); «cadmpeg» = «FFmpeg для CAD», НЕ картинки |
| **ИСТОЧНИКИ ГЕОМЕТРИИ** | **`READ\SKILL_creo_geometry_sources.md`** | `SolidPrimdata` = **тесселяция** (для показа, НЕ точные размеры); точная геометрия — `VisibGeom`/`NovisGeom` (прототипы) |
| **`srf_array` — МОСТ «элемент ↔ геометрия»** | `Creo\SKILL_creo_grabli.md` **§159** | `VisibGeom.active_geom` (58) · `NovisGeom.inactive_geom` (115) · `ActDatums.act_datum_geoms` (12); поля `geom_id · geom_type · feat_id`. Схема объявлена ОДИН раз (`fb`=структура), записи — потоком (**не считать записи по числу полей**) |
| **🔴 МОСТ `feat_id` = `symbol_key` НАЙДЕН; ТЕКСТА ИМЕНИ В ФАЙЛЕ НЕТ** | `Creo\SKILL_creo_grabli.md` **§160** | `srf_array.feat_id` (`00 63`) **=** `feat_defs_917.symbol_key` (`00 63`); `id` в `FeatDefs` = `fb e3` — **ссылка**; `table_id` ПУСТ; `#FeatDefsIndex` = список кодов (`f8 06`, слова по 2 байта). Имена (EXTRUDE/ROUND/«ВЫТЯГИВАНИЕ») = **0 вхождений** ⇒ **текст только J-Link** |
| **🔴 `parent_feats` = МАССИВ ID РОДИТЕЛЕЙ (литейка)** | `Creo\SKILL_creo_grabli.md` **§161** | `f8 <N>` → **N СЛОВ по 2 байта** (не N байт!): `@0x28272 f8 03 → 0xA029·0x9EAA·0xA068` · `@0xADDC4 f8 02 → 0xA029·0x9F2F` · `@0x1DFA79 f8 01 → 0xA029`; `GeomOwn_feat_id_arr` → владелец `0xA029`; `owner_feat_revnum`=22. Диапазон = с `feat_id` ⇒ **шкала одна**. ⚠️ 11≠найденные 6 — нужен J-Link |
| **ГРАБЛЯ №12: СДВИГ НА 1 БАЙТ при чтении массива** | `Creo\SKILL_creo_grabli.md` **§161** | данные начинаются с `m.start() + len(name) + 3` (имя+NUL+`f8`+`N`). Сдвиг дал `0x299E` вместо `0xA029` — **правдоподобная ложь**; проверять на смысл (диапазон `feat_id`) |
| **🏆 ЖИВОЙ CREO: ФОРМУЛА `−910` ПОДТВЕРЖДЕНА (8 совпадений) + ТЕКСТ ИМЁН** | `Creo\SKILL_creo_grabli.md` **§162** | `#FEAT id=99 TYPENAME=ВЫСТУП SUB=Вытягивание TYPENUM=TYPE_7` = `feat_defs_917` ✅ · ОТВЕРСТИЕ TYPE_1=`911` · ВЫРЕЗ TYPE_6=`916` · ОПОРНАЯ ПЛОСКОСТЬ TYPE_13=`923` · УКЛОН TYPE_17=`927` · СКРУГЛЕНИЕ TYPE_3=`913`. **Запуск:** `tree_probe.bat` + Creo живой (`parametric.exe`, cwd `Z:\PTC\CREO-START\START-STD`). **ГРАБЛИ запуска №13–16** |
| **ПРИРОДА ТИПОВ ФАЙЛОВ (5 прогонов J-Link)** | `Creo\SKILL_creo_grabli.md` **§162** | `PART`=дерево+размеры · `PART/SKEL_MODEL`=**только датумы/кривые, тел НЕТ** · `PART/BULK`=**FEAT=0, но параметры читаются** · `ASSEMBLY`=**КОМПОНЕНТ TYPE_89** + `ОБОЗНАЧЕНИЕ`/`ТИП`/`ФОРМАТ` |
| **⚠️ `ListParents()` J-Link = ПУСТО ( vs `num_parents`=11 в файле)** | `Creo\SKILL_creo_grabli.md` **§162** | `parents=[]` у ВСЕХ моделей ⇒ поле `parent_feats` (§161) — **единственный рабочий источник родителей** |
| **🏆 НОМИНАЛЫ: В ФАЙЛЕ НЕТ, ЕСТЬ В J-Link + `arch_dims` (РАЗОБРАНО)** | `Creo\SKILL_creo_grabli.md` **§163** | Записи `dN` в файле читаются (`dim_name`·`mod_type`·`feat_id`·`ft_type`), но **значение = ССЫЛКА**: `d45`=**8.0** и `d24`/`d34`=**16.0** имеют **ИДЕНТИЧНЫЕ байты** ⇒ не номинал. Отвергнуты замером: f32/f64/f16/текст/int/массив (0–противоречия). **ИСТИНА:** текущий номинал — **J-Link `#DIM val=52.0`**; архив — `arch_dims` (**11 855 моделей**, `{"d9":54.3906}`); **история** — `arch_dim_ch` (224 845 строк, `old_val`→`new_val`, kind='размер') |
| **🔥 РАЗНЫЕ РЕВИЗИИ = РАЗНЫЕ НОМИНАЛЫ** | `Creo\SKILL_creo_grabli.md` **§163** | `CTKD_015_23_001`: `arch_dims`=**54.3906** (02.02.2023) vs J-Link=**52.0** (живой файл) ⇒ **история размеров РАБОТАЕТ**, показывать в ПЛМ |
| **ГРАБЛЯ №17: одинаковые байты у РАЗНЫХ значений = ССЫЛКА** | `Creo\SKILL_creo_grabli.md` **§163** | правило дома «если одно число у всех — это ссылка» (GRABLI §136); проверено на 3 параметрах |
| **🏆 ОБЩАЯ КАРТА ФАЙЛА (48 секций) + `dim_array` РАЗОБРАНА** | `Creo\SKILL_creo_grabli.md` **§164** | `#UGC:2 PART **1873**` · `#BasFullData 0x30906 → dim_array f8 44 (68)`; поля: `type`·`dim_type`(0x3E)·`feat_id`(0x63=99)·`value`·`nominal_value`·`tol_type`·`digits`·`bound`. **НОМИНАЛА НЕТ — структурно:** `value`=`bck_value`=`nominal_value` = `2f 4a 00` (ОДИНАКОВЫ у разных размеров) и `0x2F4A00` > размера файла ⇒ **КОД, не величина** |
| **ГРАБЛИ МЕТОДА №18–21 (номиналы)** | `Creo\SKILL_creo_grabli.md` **§164** | ❌ искать «совпадения чисел» перебором вместо чтения **имён полей** · парсер брал байты ПЕРЕД именем (значение — **ПОСЛЕ** `e0 <len> "имя" 00`) · `f8 <N>` = **N 2-байтных слов** · смещение считать `len(name)+1` |
| **ВОССТАНОВЛЕНИЕ ДВОЙНОЙ КОДИРОВКИ** | `Creo\SKILL_creo_grabli.md` **§158** | формула `chr(cp1251(байт))`, 5 шагов; **НЕ применять декод дважды** |

**⚠️ ГРАБЛИ НОГИ (не повторять):** `#FeatDefs` (раздел) ≠ `feat_defs_<N>` (запись); перебор баз — метод ложных
ответов (истина = совпадение со СМЫСЛОМ); `editor` с `old_text` = заголовок соседней секции ТЕРЯЕТ её
(лечение: `insert_line` + проверка `Select-String '^## '`).

## 🔴 Нога 29.10.2026 — плотность/масса и карточка материала (ЗАКРЫТО)

| Тема | Где | Суть |
|---|---|---|
| **Плотность/масса/объём из `.prt`** | `READ\SKILL_creo_read_mass_double.md` + код `TOOLS\ftype_probe\creo_full.py::mass_properties` | схема `E3 32` + 7 байт + перебор ведущего байта `0x30..0x4F`; плотность = `MASS/VOLUME` |
| **🏆 МАССА/ОБЪЁМ/ПЛОЩАДЬ — СЕКЦИЯ `mass_prop` (НЕ `PRO_MP_MASS`!)** | `READ\SKILL_creo_mass_prop.md` **+ §175** | Секция `mass_prop_data→p_mp_report_data→mass_prop`: `volume`/`surfarea` = `00 2D <7 байт>` lead **0x40**; `density` = `00 23 <7 байт>` lead **0x3E** (=7.85e-06 кг/мм³ СТАЛЬ). **МАССА = volume × density** (НЕ хранится!). **СВЕРЕНО С J-Link: 0.0234408764602364 — 16/16** ✅. ⚠️ `PRO_MP_MASS` — «схемное», НЕ масса. Файлы `-z` без `mass_prop` — законно |
| **Правка кода 29.10.2026** | `creo_full.py` строки 79–84 | снята ЖЁСТКАЯ граница `6e-6…9.5e-6` («металл») → окно `1e-9…1e-2`; она отбрасывала верный ответ (чугун `10.3 г/см³` → `None`) |
| **Сверка** | J-Link `mass_probe.bat` | `din912` → файл `0.02894438244 кг / 3618.0478 мм³` = **8.0 г/см³**; J-Link `0,0289444 / 3618,05` — совпадение до 10 знаков |
| **Карточка материала В ДЕТАЛИ** | `READ\SKILL_creo_tree_jlink_etalon.md` | 30+ полей: `PTC_MASS_DENSITY`, `_YOUNG_MODULUS`, `_POISSON_RATIO`, `_HARDNESS`, `_CONDITION=STEEL`, `_MATERIAL_SOURCE`, `_MATERIAL_ID`, `PTC_UNITS_*` |
| **Наследование материала** | там же | каналы `PTC_MASTER_MATERIAL` / `_REPORTED_` / `_ASSIGNED_` ⇒ у потомка (`ctkd.prt`) карточки НЕТ — брать у родителя |
| **Имя материала** | там же | `\xe3\x33 <строка>` → `V-CH_50` (русский алиас `ВЧ-СБ-50` — отображение Creo) |
| **Грабли (General)** | `CORE\SKILL_core_grabli_general.md` | общие инженерные грабли агента |
| **Грабли PLM** | `Creo\PLM\SKILL_creo_plm_grabli.md` | грабли и догмы PLM Reader |
| **Грабли Creo** | `Creo\SKILL_creo_grabli.md` | грабли и открытия формата Creo |
| **ПОКРЫТИЕ ПАРСЕРА** | `READ\SKILL_creo_tree_jlink_etalon.md` | папка Электон: **324 файла → читаются 302 (93 %)**; **21 «нулевых» — ВСЕ с суффиксом `_z`/`-z`** = заготовки без дерева (парсер прав) |
| **КОДЫ `b` ПО ФАЙЛАМ + ПАРЫ** | там же | `3`=фичеры · `5`=плоскости · `21`=ОСИ · `25`=РАЗМЕР · `2`=компонент; **5 пар «фичер↔размер»: `id=N` фичер + `id=N+1` `b=25` — имя совпадает** |
| **`names_table` — ПОЛЕ ВНУТРИ `MdlStatus`** | там же | в TOC секции `names_table` **НЕТ**; есть `MdlStatus` ⇒ это поле схемы. **Мой парсер и `feat_records.py` читали одни байты** |
| **`feat_records.py` — под ДРУГУЮ версию Creo** | `TOOLS\ftype_probe\feat_records.py` | требует `featssrf`/`cutextrude` — в файлах Электона **0 вхождений** ⇒ **0 записей**. Адаптировать под маркер `\xf6` |
| **АРТЕФАКТ `\xe3` → ведущая `3`** | `READ\SKILL_creo_tree_jlink_etalon.md` | `'3M16x1.5'`=`M16x1.5` · `'3PRO_MP_CSYS'`=`PRO_MP_CSYS` · `'3GEOMETRY'`=`GEOMETRY` — потерянные имена `.prt` |
| **Грабли (General)** | `CORE\SKILL_core_grabli_general.md` | общие инженерные грабли агента |
| **Грабли PLM** | `Creo\PLM\SKILL_creo_plm_grabli.md` | грабли и догмы PLM Reader |
| **Грабли Creo** | `Creo\SKILL_creo_grabli.md` | грабли и открытия формата Creo |
| `DAVYDOVKA\` | `SKILL_creo_davydovka_creoson_map.md` (карта Давыдовка ↔ CREOSON) |
| `INFRA\` | `SKILL_creo_creostart_fleet.md` (флот, старт машин), `SKILL_creo_object_creoson_tests-01_asm.md` (объектные пробы) |
| корень | этот индекс + `cards\` (карты моделей, сырые близнецы) + `Creo\READ\SKILL_creo_read_core.md` (чтение файлов «в лоб»: история, упакованные числа, оглавление, параметры и отношения; §8.70–8.81 от 28–29.09.2026; инструмент `plm_reader` V24) + `CREO_MAP.md`, `SKILLS_MAP.md` |
| проверка хозяйства | **спека прогона — `D:\AI\СПЕКИ\СПЕКА_ПРОВЕРКИ_CREO.md`** (установка/настройки `CREO-START`, библиотеки `Libraries`, склад `Work`, тормоза, ошибки, предложения). Читается целиком до первого действия; живые файлы Creo не менять |
| **СТОРОННИЕ ПЛАГИНЫ (архив)** | конспекты B&W Plugins Suite перенесены в урну `D:\AI\tmp\log\urn\repo_cleanup_2026-12-09\B&W\` (03.10.2026: 15 модулей SMART\*, `protkdat`, FlexNet:6501; **ничего не установлено**). Взятое в развитие (52 проверки, правила, feature_rename) — `D:\AI\ЭСТАФЕТЫ\PLAN_AGENT_EVOLUTION.md` § UPGRADE; канал — `API\SKILL_creo_api_ecosystem.md` § «СТОРОННИЕ ПЛАГИНЫ» |

## КАК ИИ НАХОДИТ СКИЛЛ (правило поиска)
1. Вход — корневой `SKILL_index.md` (домен Creo) → **этот файл**.
2. Здесь — таблица подразделов; идти прямо в файл по пути `Creo\<подраздел>\SKILL_*.md`.
3. Ключевые слова для поиска — в поле `when` шапки каждого скилла.
4. В каждом подразделе есть свой `_INDEX.md` (если агент уже внутри папки).

## ИСТОЧНИКИ ДОКУМЕНТАЦИИ (только чтение)
Все хелпы/PDF/API-руководства — в установке `D:\PTC\CREO12` (полная карта и языки —
`SKILL_creo_docs_map.md`; разбор каналов — `SKILL_creo_api_ecosystem.md`).
Копии-дубли PTC в репо удалены словом пользователя 22.09 (в гит не возвращать); справка — в установке `D:\PTC\CREO12` (карта: `SKILL_creo_docs_map.md`).
Временная папка разбора `D:\AI\ИЗУЧИТЬ\CREO` разбирается и удаляется пользователем — на неё *(исторический пример, файла может не быть)*
в скиллах не опираться.# Creo Binary Analysis Skills
- [Matrix Extraction](D:\AI\repo\Creo\READ\SKILL_creo_read_asm_matrix.md)
-   * * R E A D \ \ S K I L L _ c r e o _ r e a d _ r e l a t i o n s _ f a m i l y . m d * *   |   R e l a t i o n s ,   F a m i l y   T a b l e ,   L i n k s   ( S t a g e   4 ) 
 
 
- [ ] **`creo-reverse-diff`** (D:\AI\repo\Creo\READ\SKILL_creo_reverse_diff.md) | Реверс-инжиниринг секций через эталонный diff.
| - [ ] **creo-read-drw** (D:\AI\repo\Creo\READ\SKILL_creo_read_drw.md) | ������ �������� .drw (Stage 5) |
| - [ ] **creo-read-mfg** (D:\AI\repo\Creo\READ\SKILL_creo_read_mfg.md) | ������ ��� .mfg (Stage 5) |

- [ ] **creo-tree-unpacker** (D:\\AI\\repo\\Creo\\READ\\SKILL_creo_tree_unpacker.md) | Изолированная распаковка 100% байтов в JSON-дерево.


===== Creo\CREOSON\_INDEX.md =====
- `SKILL_creo_creoson_routine.md` — CREOSON для рутины: полный практический разбор (18 групп, 199 функций, сценарии, грабли: кириллица, перезапуск, PID)
- `SKILL_creo_creoson_workflow.md` — полный цикл работы в CREOSON (подключение, папки/переключение, чтение/запись)
- `SKILL_creo_creoson_pfc_map.md` — CREOSON ↔ PTC `pfc*`: карта соответствия, проба прямого чтения через JLINK, карта JLINK-примеров


===== Creo\CREOSON\SKILL_creo_creoson_workflow.md =====
---
name: creo_creoson_workflow
system: Creo
description: Use when: практическая работа в CREOSON от начала до конца — подключение, рабочие папки и ПЕРЕКЛЮЧЕНИЕ, открытие/закрытие, чтение/запись, ограничения среды
when: creoson, workflow, connect, sessionId, creo:pwd, creo:cd, file:open, file:erase, переключение, рабочая папка, вывод команд
priority: critical
date: 22.09.2026
---
# CREOSON: ПОЛНЫЙ РАБОЧИЙ ЦИКЛ (как работать и переключаться)
Спутники: `SKILL_creo_creoson_complete.md` (карта API), `SKILL_creo_creoson_sessions_workdirs.md`
(сессии и папки, живые пробы), `SKILL_creo_commands.md` (быстрый выбор команды),
`SKILL_creo_creoson_write_rules.md` (пишущие), `SKILL_creo_creoson_rename_mechanism.md`,
`SKILL_creo_copy_assembly_project.md` (копия проекта).

## 1. Канал и ручка сессии
- Эндпоинты: `POST http://127.0.0.1:8080/creoson` (JSON) и `/server`; порт дома 8080
  (creoson 3.0.2, JRE Java 25 — штатный).
- ПЕРВЫЙ вызов — `connection:connect {}` → `sessionId` (верхний уровень ответа, НЕ в `data`).
  Далее `sessionId` кладётся в КАЖДЫЙ запрос на верхний уровень.
- Ответ: `{"status":{"error":false},"data":{...}}` либо `{"status":{"error":true,"message":"..."}}`.
- Ошибка со словом session → новый `connection:connect` и повтор.

## 2. Рабочие папки и ПЕРЕКЛЮЧЕНИЕ
- `creo:pwd` → `{"dirname":"..."}` (в старых сборках data бывает строкой И словарём — обрабатывать оба).
- `creo:cd {dirname}` → меняет рабочую папку. НЕ перепривязывает уже загруженные модели.
- `creo:list_files {filename:"*маска*"}` → файлы рабочей папки. Параметр называется
  `filename` (НЕ `file`!); без параметра/с `"*"` — все; с `"*.asm"` — только сборки.
- `creo:list_dirs {dirname}` → подпапки рабочей папки.
- `server:pwd` — только на эндпоинте `/server`; рабочая папка самого creoson (от сессии не зависит).
- К КАКОМУ Creo прицеплен сервер — сверять `creo:pwd` + `file:list` с ожиданием.

## 3. Модели: открыть / показать / выгрузить
- `file:list` → модели, открытые в сессии (источник истины по сессии).
- `file:open {file, dirname?, display}` → загрузить; `display:true` — показать окно.
- `file:get_fileinfo {file}` → `dirname` + `revision` (путь приходит с УДВОЕННЫМ диском `D:D:\...`).
- `file:display` / `file:close_window` / `file:erase`.
- `file:erase {file}` — выгрузить. `file:erase_not_displayed` сессию ПОЛНОСТЬЮ не чистит —
  нужен цикл `file:erase` по `file:list`.
- `file:save {file}` → пишет НОВУЮ версию `name.ext.N` (не перезапись).
- ⚠ `file:open` по имени, уже загруженному в сессию, отдаёт модель ИЗ ПАМЯТИ (одноимённая
  копия в другой папке это НЕ перебивает).

## 4. Чтение (безопасно на сессии инженера)
`parameter:list`, `file:massprops`, `file:relations_get`, `bom:get_paths`, `drawing:list_models`,
`file:has_instances`, `file:list_instances`, `familytable:list_tree`, `creo:get_config`.

## 5. Запись (осторожно; в доме — в полигоне или по слову)
`file:rename {file,new_name,onlysession:true}`, `file:save`, `file:backup {file,target_dir}`
(требует ОТКРЫТУЮ модель: `File '<name>' was not open.`), `parameter:set`, `file:relations_set`,
`interface:export_pdf`, `interface:export_image` (filename БЕЗ пути с `:`; модель показать).

## 6. Переименование и копия (кратко)
- Rename — только `onlysession:true` → `file:save` (дисковый `file:rename` = General Error).
  См. `SKILL_creo_creoson_rename_mechanism.md`.
- Копия проекта (сборка+детали+чертежи+спутники+семейства) — `SKILL_creo_copy_assembly_project.md`.

## 7. Ограничения среды (живые факты 22.09.2026)
- Один creoson = ОДИН Creo. При 2+ запущенных Creo свежий creoson на `connect` возвращает
  `Unable to connect to Creo; more than one instance of Creo is running` и роняет JVM (`hs_err`).
  Уже привязанный creoson продолжает работать. Полигонные пробы — только при ровно одном Creo.
- `kill_creo` бьёт `xtop`+`nmsd` по имени (ВСЕ инстансы) и рвёт JLINK — ЗАПРЕЩЁН.
  `stop_creo` закрывает ТОЛЬКО прицепленный. Адресно — `Stop-Process -Id <pid>` (по `Get-Process xtop`).
- После `stop_creo` JVM creoson пересоздаётся сторожем и встаёт к новому единственному Creo.
- `familytable:list_tree` на БОЛЬШИХ семействах (сотни строк: `din912`, `pin_split`) — долго/висит;
  вложенность проверять через `file:has_instances` на промежуточном исполнении (составное имя
  `ИСПОЛНЕНИЕ<GENERIC>`; у промежуточного `has_instances=true`).
- ПРЕРЫВАНИЕ долгого вызова CREOSON (kill своего скрипта) подвешивает JVM/Creo (порт слушает,
  `connect` таймаутит) → сброс creoson+Creo ПО PID и подъём заново.

## 8. Кириллица (важно!)
Пути/имена с кириллицей через PowerShell `Invoke-RestMethod` ИСКАЖАЮТСЯ (`?` вместо букв:
`Directory does not exist: Z:/PTC/CREO-START/?????????/???????`). Кириллические пути гонять
ТОЛЬКО из Python (JSON + UTF-8), как в `D:\AI\PROBA\smartcopy.py`. *(исторический пример, файла может не быть)*

## 9. Живой цикл (эталон)
`connection:connect` → `creo:cd` «рабочая папка» → `creo:list_files` → `file:open {display:false}`
→ чтение/правка → `file:save` → `file:erase` → `creo:cd` обратно. Перед любой пишущей операцией
сверять `creo:pwd` с целевой папкой.

## 10. Конфиг полигона и общий `config.pro`
- Creo читает `config.pro` из START-IN папки (та, куда `cd /d` обёртки запуска).
- «Полный матч» без копирования: положить в start-in папку полигона БОЕВОЙ
  `Z:\PTC\CREO-START\START-STD\config.pro` — он ссылается на общие `Z:`-ассеты (шаблоны,
  `MY_ESKD.dtl`, шрифты), а TEMP/trails у него локальные. Тяжёлые ассеты (`НАСТРОЙКИ` 431 МБ,
  `Libraries` 14 ГБ) НЕ копировать — читать с `Z:`.
- Признак, что конфиг прочитан: новый трейл в `trail_dir` из конфига, а не в папке старта.

## 11. Тестовые модели mfg и семейств (Z:, только чтение; копировать можно, ЗАПИСЫВАТЬ нельзя)
Папка `Z:\PTC\Work\000_51 DF Держатели форм\000_1 DF-STP2 СТАНДАРТНЫЕ ИЗДЕЛИЯ ДФ\`:
- семейства-генерики: `df-stp2-gdf` (prt + asm), `df-stp2-sh-01/02`, `df-stp2-vdf`, `df-stp2-vz`, `df-stp2-vp`;
- ускорители исполнений (файлы экземпляров): `*.xpr` (`df-stp2-gdf-01.xpr`, `df-stp2-vp-19_05x18.xpr`, …),
  `*.tph` (`df-stp2-gdf.tph.1`, `df-stp2-gdf_tmp.tph.1`);
- сопутствующие типы: `.m_p` (процесс/мануфактуринг), `.mrd`, `.crc`, `.dsn`, `.stk`, `.tst`;
- рядом крупные проекты (напр. `23-1017GRI 2кап чистовой BDF 5 1_2''`), их копии — в `D:\AI\PROBA\…`.
- `Держатель форм`: сборка с компонентами вида `рычаг верхний` + `рычаг верхний.MFG` + `рычаг нижний.MFG`
  (обработки — одноимённые `.mfg`); в `Z:\PTC\Work\…` встречаются `*.mfg.1`, `ст-чпу-2-mfg.asm.1`, `.tph`.
- mfg-набор для проб (перенесён в `D:\AI\PROBA\mfg_test`): *(исторический пример, файла может не быть)*
  `Z:\PTC\Work\000_02 ST Стеклосфера\СТ-ЧПУ-02 Угловой стол многофункциональный\ст-чпу-2-mfg.asm`
  (обработка → ссылочная сборка `ст-чпу-2.asm` → 5 деталей).
- Живые прогоны умной копии (22.09.2026): семейство `df-stp2-gdf` (таблица сохранена, 3 исполнения
  `DF-STP2-GDF-01/02/03`) и mfg `ст-чпу-2-mfg.asm` (13 моделей, все `error:false`) —
  подробности в `SKILL_creo_copy_assembly_project.md`.


===== Creo\STANDARDS\SKILL_creo_model_nature.md =====
---
name: creo-model-nature
system: Creo
description: Use when: определяешь природу модели (деталь / сборка / производство-мануфакчуринг) или правишь параметр ТИП, ПАРТИЯ; защита производственных моделей от массовых правок
when: ТИП, тип модели, производство, мануфакчуринг, ПАРТИЯ, чесалка, typcheck, оснастка, заготовка, приспособление
priority: high
---
# ПРИРОДА МОДЕЛИ: деталь / сборка / ПРОИЗВОДСТВО (23.09.2026)

## 1. Правило
Параметр `ТИП` (ограниченный) должен соответствовать природе модели:
| природа модели | `ТИП` | как выглядит |
|---|---|---|
| деталь (`.prt`) | `Деталь` | — |
| обычная сборка (`.asm`) | `Сборка` | — |
| **производственная модель** (мануфакчуринг, оснастка) | **`Производство`** | **выглядит как обычная сборка!** |

⚠️ Главная ловушка: производственная модель — это `.asm`, и по внешнему виду, составу и API она неотличима
от сборки. Если «лечить» её как сборку, ей поставят `Сборка` и испортят классификацию.

## 2. НЕОСПОРИМЫЕ ПРИЗНАКИ (проверено 23.09.2026, а не «по параметрам»)
Главное правило дома: природу модели доказывают **факты Creo**, а не параметры (их пишем мы же,
и там встречается наследие — например `ТИП = «3»` в старых файлах).

1. **Расширение файла `.mfg`** — самый быстрый и надёжный признак производственной модели
   (`model.GetFileName().endsWith(".mfg")`). В дереве дома таких файлов **414** (`.mold`/`.cast` — 0).
   Пример: `…\РЕЗЕЦ ТОКАРНЫЙ РЕЗЬБОВОЙ ВНУТРЕННИЙ\d25\d25.mfg.1`.
2. **C-API: `ProMdlSubtypeGet(model, &subtype)`** (`ProMdl.h:795`), перечислитель `ProMdlsubtype`
   (`ProMdl.h:63-92`) — полный законный список подтипов:
   `PROMDLSTYPE_ASM_DESIGN` (конструкторская сборка), `PROMDLSTYPE_MFG_NCASM` (manufacturing assembly),
   `PROMDLSTYPE_MFG_NCPART`, `PROMDLSTYPE_MFG_EXPMACH`, `PROMDLSTYPE_MFG_CMM`,
   `PROMDLSTYPE_MFG_SHEETMETAL`, `PROMDLSTYPE_MFG_CAST`, `PROMDLSTYPE_MFG_MOLD`, `PROMDLSTYPE_MFG_DIEFACE`,
   `PROMDLSTYPE_MFG_HARNESS`, `PROMDLSTYPE_MFG_PROCPLAN`, `PROMDLSTYPE_ASM_NCMODEL`,
   `PROMDLSTYPE_ASM_PROCPLAN`, `PROMDLSTYPE_PART_SHEETMETAL`, `PROMDLSTYPE_PART_SOLID` и др.
   Для наших задач достаточно отличить `ASM_DESIGN` от группы `MFG_*` (Mold/Cast в доме не встречаются).
3. **JLink: `Model::GetSubtype()` в нашем `pfcasync.jar` НЕТ**, а `instanceof pfcMFG.MFG`
   (`com.ptc.pfc.pfcMFG.MFG extends pfcModel.Model`) даёт **false даже для `.mfg`-модели** — проверено
   пробой (`mfgcheck`): `d25.mfg.1` → тип `1`, объект MFG = false. Значит в Java-движке опираемся на
   **расширение** и, при нужде, на C-API.
4. **`ModelType` (JLink)**: код 0 = сборка, 1 = деталь; производственная `.mfg`-модель отдаёт 1 —
   по типу модели производство и сборку не различить.
5. Маркеры дома `ТИП = Производство` и параметр `ПАРТИЯ` — **только подсказка**, не доказательство:
   у «производственных» `.asm` дома (напр. `p-515-300_008am-03.asm.1`) тип сборки (0) и никаких
   признаков MFG; это **оснастка**, которую дом так пометил.

## 2б. РОЛИ КОМПОНЕНТОВ — «кто есть кто» (API Creo, проверено 23.09.2026)
Тот самый «опрос», который есть у Давыдовки (`index_rename.creojs`):
- **`ComponentFeat.GetCompType()`** → `ComponentType`:
  `0 COMPONENT_WORKPIECE` (**заготовка**), `1 COMPONENT_REF_MODEL` (**ссылочная модель** = деталь проекта),
  `2 COMPONENT_FIXTURE` (**оснастка/приспособление**), `3 COMPONENT_MOLD_BASE`, `4 MOLD_COMP`,
  `5 MOLD_ASSEM`, `6 GEN_ASSEM`, `7 CAST_ASSEM`, `8 DIE_BLOCK`, `9 DIE_COMP`, `10 SAND_CORE` (**стержень**),
  `11 CAST_RESULT` (**результат литья**), `12 FROM_MOTION`, `13 NO_DEF_ASSUM`, `14 NONE` (нет роли).
- Оснастка ещё находится по признакам наладки: `FeatureType.FEATTYPE_FIXTURE_SETUP = 91`
  (`model.ListFeaturesByType(...)`, как в Давыдовке `creoRenameFixtureComponentIds`).
- **Вывод для дома**: производственную сборку можно доказать БЕЗ параметров — по ролям состава
  или по типу модели. Что подтвердилось на живых файлах:
  `d25.asm` → `D25.prt` = ссылочная модель, `D25Z.prt` = **ЗАГОТОВКА**;
  `p-b9210_10505.asm` → `P-B9210_10505.prt` = ссылочная модель, `P-B9210_10505_Z.prt` = **ЗАГОТОВКА**;
  `p-515-300_008am-03.asm` → ссылочная модель (заготовки нет);
  `sbsb.asm` → `D25.prt`, `PLATINA.prt` = **нет роли (14)** — то есть «приспособление» НЕ всегда помечено ролью.
- Тип модели: **`Model.GetType() == ModelType.MDL_MFG` работает** (`d25.mfg` → MDL_MFG); числовые значения:
  `MDL_ASSEMBLY=0`, `MDL_PART=1`, `MDL_DRAWING=2`, `MDL_MFG=6`. Проверять в try/catch — у нетиповых
  файлов тип может бросить `XUnusedValue` (замечание Давыдовки).
- Проба: у самой `.mfg`-модели `ListItems(ITEM_FEATURE)` бросает `XUnimplemented` — роли её компонентов
  читать иначе (через `pfcMFG.MFG.GetSolid()`/признаки наладки); это долг пробы.

## 2в. ДАВЫДОВКА — где это уже решено (кто и что)
Давыдовка (`D:\AI\ИЗУЧИТЬ\ДАВЫДОВКА\creoJS\creo_bom_js`, карта дома `Creo\DAVYDOVKA\SKILL_creo_davydovka_creoson_map.md`, *(исторический пример, файла может не быть)*
конспект `STUDY_NOTES.md`) — единственный источник в доме, где производство разобрано по фактам:
| Что | Где |
|---|---|
| проверка «модель производственная» | `index_rename.creojs` → `creoRenameIsManufacturingModel` (каскад: `Model.Descr.Type === pfcModelType.MDL_MFG`, `isInstanceOf('pfcMFG')`, наличие `GetSolid`, `String(Type).indexOf('MFG')`) |
| роль компонента (заготовка/ссылочная/оснастка) | там же → `creoRenameComponentKind` (`feature.CompType` ↔ `pfcComponentType.COMPONENT_*`) |
| оснастка через признаки наладки | там же → `creoRenameFixtureComponentIds` (`FEATTYPE_FIXTURE_SETUP`, дети первого поколения) |
| **скан рабочей директории** | `rename.js` → `scanDirectory()` / `runFolderScan()` → `CreoJS.scanCreoRenameDirectory(...)`; на стороне Creo — `session.ListFiles(filter, latestOption, directory)` |
| правило копии | комментарий: «Обработкой может быть только сборка: деталь бывает заготовкой, но не MDL_MFG» |

## 2а. Как выглядит производственный набор (изучено на `d25`)
Папка `…\d25\` содержит: `d25.mfg.1` (производственная модель), `d25.asm.1` (сборка),
`d25.prt.1` (деталь), **`d25z.prt.1` (заготовка — суффикс `z`)**, **`platina.prt.1` (приспособление)**,
`sbsb.asm.1` (ещё сборка). Вывод: в производственной папке рядом живут заготовки и приспособления,
и «по имени/параметрам» их не отличить — нужны признаки из п.2 (расширение/подтип).

## 3. Что ещё живёт в производстве (слово хозяина: пока НЕ ЛЕЗЕМ, только изучаем)
- **заготовка** (workpiece / billet) — деталь, привязанная к производственной модели;
- **приспособления** (fixtures) — сборки оснастки;
- возможные свои значения `ТИП`/`ТИП2` (`Технология` уже есть в списке вариантов `ТИП2`).
Правило: в папках производства массовых правок не делать; при сомнении — спросить хозяина.

## 4. Правила безопасности для инструментов (чесалка `creo_comb`)
- Производственными считаются (и **не «лечатся»**): модели `.mfg`; модели с типом `MDL_MFG`;
  сборки, в составе которых есть компоненты с ролями **заготовка / ссылочная модель / оснастка**
  (`GetCompType()` 0/1/2). Маркеры дома (`ТИП=Производство`, `ПАРТИЯ`) — только подсказка.
- `typcheck` показывает их строкой `производственная (факты Creo) … — не трогаем`.
- `add` (правка) **не открывает `.mfg`** и **не меняет `ТИП`** у производственных; остальное лечит как обычно.
- Режим `roles <папка>` — читаемый отчёт «кто есть кто» (состав с ролями) для разбора производства.
- Прогон `add` по производственной папке — только по явному слову хозяина.

## 5. Грабли (из проб 23.09.2026)
- **Creo отдаёт модель из СЕССИИ по имени.** Если правишь копию в другой папке, а модель с таким именем
  уже открыта (или находится по `search.pro`), можно править/сохранить не тот файл. Проверка после
  `Save()`: новая версия обязана появиться **именно в целевой папке** (чесалка печатает
  `новая версия: <файл>` либо `ВНИМАНИЕ: новой версии в этой папке не видно…`).
  Для проб — давать копиям **уникальные имена** или перезапускать Creo.
- `ModelType` в API: код **0** = сборка, **1** = деталь (по нашим `dump`); тип мануфакчуринга в OTK —
  `MDL_MFG`, но дом различает производство по маркерам из п.2.
- Файлы хранятся версиями (`x.asm.1`), и JLink **не принимает** имя с версией
  (`XUnknownModelExtension`) — открывать через базовое имя (так делает `creo_comb.openAny`).

## 6. Связанное
`Creo\SKILL_creo_templates.md` (эталоны), `SKILL_creo_parameters.md` (параметры дома),
`agent\dev\PROGRAM_REGISTRY.md` (`creo_comb` — чесалка, режимы `scan/add/typcheck/dump`).


===== SKILL_index.md =====
---
name: index
system: общее
description: Карта всех скиллов репо по доменам: что где лежит и куда смотреть
when: навигация, где что, карта скиллов, список скиллов, какой скилл, домены
priority: critical
date: 30.11.2026
---

# КАРТА СКИЛЛОВ РЕПО (D:\AI\repo)
Один скилл = одна зона знания. Домены не дублируют друг друга. Ищи нужный раздел поиском (`Select-String`), не читай карту целиком без необходимости.

## ОПРЕДЕЛЕНИЕ ТЕРМИНА
**СКИЛЛ** (в этом доме) = **файл с именем `SKILL_*.md`** внутри репо (без папок `backup/`).
- «Сколько скиллов» = считать `SKILL_*.md` на диске (не по тексту этой карты).
- «Скиллы направления X» = `SKILL_*.md` внутри каталога направления X.

---

## БЫСТРАЯ МАРШРУТИЗАЦИЯ (КРИТИЧЕСКИЕ ПРАВИЛА)
- **Правка файлов и команд (ВСЕГДА перед правкой):** `CORE\SKILL_core_edit_gotchas.md` — **critical**, обходы граблей: BOM, EOL/CRLF, кириллица в `.ps1`, `old_text`, лимит 5 КБ, кавычки, `;`, таймауты. **§0 — маршрут перед правкой (разведка → выбор метода).**
- **Разведка перед чтением (ВСЕГДА перед чтением файла/папки):** `CORE\SKILL_core_recon.md` — **critical**, сначала «сколько» (размер в байтах/строки; по папке — число детей и глубина), потом точечное чтение; против «уперся в лимит → петля».
- **Параллельные ноги (ВСЕГДА перед git):** `CORE\SKILL_core_parallel_legs.md` — **critical**, закон общих репозиториев `D:\AI\repo` и `D:\AI\tools`: коммит только с pathspec, чужой staged и rebase не трогать.
- **Анти-галлюцинации (ДО утверждений о фактах/путях):** `CORE\SKILL_core_anti_hallucination.md` — **critical**, уровни ФАКТ / ПРЕДПОЛОЖЕНИЕ / НЕТ ДАННЫХ, запрет имитации проверки, презумпция существования.
- **Культура файлов и адресов дома:** `CORE\CULTURE_files.md` — адреса логов, отчетов, урны (`D:\AI\tmp\log\urn\<исполнитель>\`), запрет выгрузки БД в GitHub, синхронизация `.clinerules`.
- **Сторож и INBOX:** `CORE\SKILL_core_watchdog_inbox.md` — **critical**, один владелец `loop_watch.lock`, снятие старых дублей PID, `[СТОП]` ≠ `КРАХ`, архив `INBOX.md` в `log\urn\cline\` перед очисткой.
- **Журнал и диагностика:** `CORE\SKILL_core_home_log_and_diag.md` — **high**, `home_log.py` (SYS/BRIDGE/PLM/LLM, `err_kind`, маскировка `?api_key=`, `atexit`, `.write.lock`), `diag_report.py` (публичный `/status` вместо `/api/health` без токена), `retention.json` `utf-8-sig` без BOM.
- **Выживание в Cline / VS Code:** `IDE\SKILL_ide_local_agent_cline.md` — **critical**, режимы §2 (ПОШАГОВО / АВТОНОМНО / ДИСПЕТЧЕР), микро-субагенты (Библиотекарь, Разведчик, Арбитр, Тестировщик), ветка Solo-Chunked, замер окна — `IDE\SKILL_ide_window_measure.md`, чек-лист перед ходом, протокол REVIVE; механизм подгрузки правил/скиллов — `IDE\SKILL_ide_cline_context_mechanism.md`. Старые пути — однострочные указатели (п.7).
- **Подсмотр/аудит хода ноги Cline (`IDE\`):** `IDE\SKILL_ide_cline_session_audit.md` — чтение пошаговой истории другой сессии (`messages.json`), поиск сессии по модели, разбор шагов, ловля петель/угадываний/несоблюдения правил.
- **Оркестрация субагентов (дом `IDE\`):** `IDE\SKILL_ide_subagent_orchestration.md` — **critical**, предполётный аудит перед `spawn_agent` (модель субагента, скилл движка, замер объёма счётчиком), бюджет окна субагента `SUBAGENT_TARGET_CTX=150000`, строгая очередь (1 за ход на локальной модели; параллельно — облако/слово владельца), входная пачка 150–200 vs выход ≤100 строк, накопительный файл, алгоритм при пустом `task_result`.
- **Здоровье ноги (самопередача):** `IDE\SKILL_ide_noga_health.md` — **critical**, шкала окна от `MAX_CTX` (§2.1: 45/70/80%, зоны ЗЕЛЁНАЯ/ЖЁЛТАЯ/ОРАНЖЕВАЯ/КРАСНАЯ), страховочные пороги вызовов (40 / 55 / 70), три признака деградации, учёт сжатий, футер `[НОГА: ...]`.
- **План и Эстафета (дорожная карта и передача смены):** `IDE\SKILL_ide_handover.md` — **critical**, триггеры `ПЛАН` / `СДЕЛАЙ ПЛАН` и `ЭСТАФЕТА` / `передай ногу`; адреса `D:\AI\ЭСТАФЕТЫ\PLAN_<ТЕМА>.md` и `ESTAFETA_<ТЕМА>.md`, обязательный состав из 11 пунктов; передача всех открытий и предложений по скиллам — §3 п.5 и §5 (БРАК при отсутствии).
- **Стартовый промпт для новой ноги:** `IDE\SKILL_ide_start_prompt.md` — **critical**, сборка самодостаточного промпта (7 блоков, шаблон, анти-паттерны); НЕ путать с эстафетой.
- **Kilo Code — индекс направления:** `IDE\SKILL_ide_kilo_index.md` — мост к закону (`AGENTS.md`), `.kilo`, отличия от Cline.
- **Замер окна ноги (единая точка IDE):** `IDE\SKILL_ide_window_measure.md` — high, Cline: `.cline\sessions` + `globalState.json`; Kilo Code: `kilo.db` mode=ro `step-finish`; пороги — дом `IDE\SKILL_ide_noga_health.md` §2.1.
- **Крахи и сбои:** `crash\SKILL_crash_constitution.md` (закон, шаблоны экземпляра и передачи) + `crash\SKILL_crash_index.md` (список всех крах-скиллов по группам). **Канон имени крах-скилла (09.12.2026):** `SKILL_crash_<симптом>.md`; проверка `D:\AI\tools\agent\dev\skills_check.py` для `crash\` — по этому шаблону (поля `executor`/`ОШИБКА` — рекомендательные).
- **Подсчет файлов и строк:** `Prog\SKILL_prog_count_files_template.md` — **critical**, счет только программным счетчиком с диска.
- **Закон шары `Z:` (PLM Reader):** `Powershell\SKILL_powershell_plm_reader_sync.md` — **critical**, шару `Z:\PTC\CREO-START\plm_reader` агенты не трогают ни в каком виде.
- **Локальный сервер Strata (модели Qwen3.8, порт 18500, ключ sk-strata, подключение Kilo/Cline):** `LLM\SKILL_llm_strata_index.md` — **critical**, где взять актуальный ключ, как поднять субагентов, что изучить для автоподгрузки/смены моделей «как Ollama», лимиты CPU/GPU и приоритет (`§7`: pool-workers, vram-reserve, профиль work, BelowNormal).
- **Реанимация Strata (после перезагрузки):** `LLM\SKILL_llm_strata_revive.md`
- **Единый вход LLM (Ollama + Strata + router):** `LLM\SKILL_llm_index.md` — **critical**

| - **Общие грабли:** `CORE\SKILL_core_grabli_general.md` |
| - **Грабли СТЕНДА (журнал ошибок стенда):** `D:\AI\tools\agent_settings\ГРАБЛИ\ГРАБЛИ.md` (вне git — отдельное направление) |
| - **Грабли PLM:** `Creo\PLM\SKILL_creo_plm_grabli.md` |
| - **Грабли Creo:** `Creo\SKILL_creo_grabli.md` |

---

### 1. Creo (CAD-система, API, чтение файлов, стандарты)
**Главный вход направления:** `Creo\SKILL_creo_index.md`
Управление Creo идет через объектный слой `pfc*` (Creo.JS, OTK/JLINK, Pro/TOOLKIT, VB API, Web.Link) или JSON-сервер CREOSON поверх JLINK.

Подразделы `Creo\` (в каждом есть свой `_INDEX.md`):
| - **PLM Core & Archives:** `Creo\PLM\SKILL_creo_plm_core.md`, `Creo\PLM\SKILL_creo_plm_archives.md` |
- **`API\`:** `SKILL_creo_creojs_api.md` (Creo.JS / `pfc*`), `SKILL_creo_api_ecosystem.md` (каналы API: OTK, JLINK, VB, Web.Link, CREOSON) — **critical**. Смежная тема (API **программ дома**) — `CORE\SKILL_core_api.md`.
- **`DOCS\`:** `SKILL_creo_docs_map.md` (карта документации, хелпов и PDF в установке Creo) — **high**.
- **`CREOSON\`:** `SKILL_creo_creoson_workflow.md`, `SKILL_creo_creoson_complete.md`, `SKILL_creo_creoson_sessions_workdirs.md`, `SKILL_creo_commands.md`, `SKILL_creo_creoson_write_rules.md`, `SKILL_creo_creoson_rename_mechanism.md`, `SKILL_creo_creoson_probe_method.md`, `SKILL_creo_creoson_routine.md`, `SKILL_creo_creoson_pfc_map.md` — **critical**.
- **`COPY\`:** `SKILL_creo_copy_assembly_project.md` (умная копия проекта со спутниками и семействами), `SKILL_creo_copy_rename.md` — **critical**.
- **`READ\` (чтение и правка файлов «в лоб» без Creo):** `SKILL_creo_raw_reader.md`, `SKILL_creo_file_format.md` (анатомия `#UGC_TOC`), `SKILL_creo_read_core.md`, `SKILL_creo_read_part.md`, `SKILL_creo_read_asm.md`, `SKILL_creo_read_asm_bom.md`, `SKILL_creo_read_drw.md`, `SKILL_creo_read_family.md`, `SKILL_creo_read_feat.md`, `SKILL_creo_read_feature_types.md`, `SKILL_creo_read_mass_double.md`, `SKILL_creo_read_mfg.md`, `SKILL_creo_read_roles.md`, `SKILL_creo_write_raw.md`, `SKILL_creo_new_file.md`.
- **`STANDARDS\`:** `SKILL_creo_company.md`, `SKILL_creo_company_config.md` (автогенерируемый паспорт), `SKILL_creo_naming_spec.md`, `SKILL_creo_drawings_eskd.md`, `SKILL_creo_templates.md` (`TPL_SOURCE`), `SKILL_creo_model_nature.md` (деталь / сборка / производство `ПАРТИЯ`), `SKILL_creo_parameters.md`, `SKILL_creo_parameters_guide.md`, `SKILL_creo_reference_limits.md`, `SKILL_creo_cards.md`, `SKILL_creo_material_parameters.md`, `SKILL_creo_material_designation.md`, `SKILL_creo_crosshatch_material_link.md`.
- **`RELATIONS\`:** `SKILL_creo_relations.md`, `SKILL_creo_relations_constitution.md`, `SKILL_creo_relations_basics.md`, `SKILL_creo_relations_examples.md`, `SKILL_creo_curves_from_equation.md`, `SKILL_creo_curves_examples.md`, `SKILL_creo_spring_compression_generator.md`, `SKILL_creo_spring_tension_master.md` — **critical**.
- **`LIT\` (литье в Relations):** `SKILL_creo_lit_analysis_patterns.md`, `SKILL_creo_lit_troubleshooting.md`, `SKILL_creo_lit_hts_aws.md`, `SKILL_creo_lit_hts_china.md`, `SKILL_creo_lit_hts_en.md`, `SKILL_creo_lit_hts_turkey.md`, `SKILL_creo_lit_hts_patents_summary_ru.md`.
- **`DAVYDOVKA\`:** `SKILL_creo_davydovka_creoson_map.md` (карта моста Давыдовка ↔ CREOSON).
- **`INFRA\`:** `SKILL_creo_creostart_fleet.md`, `SKILL_creo_object_creoson_tests-01_asm.md`, `SKILL_creo_z_drive.md`.
- **Корень `Creo\`:** `CREO_MAP.md`, `SKILLS_MAP.md`, `SKILL_creo_index.md`, `SKILL_creo_grabli.md`, `README_jlink_direct.md`, (архивы склада `\\Backup\Public\АРХИВЫ`). Перенесены: `SKILL_creo_jlink_direct.md`→`API\`, `SKILL_creo_directions_mfg_gdt.md`/`SKILL_creo_mfg_parameter_blocks.md`/`SKILL_creo_parameter_graph_navigation.md`/`SKILL_creo_materials_creo_detailed.md`→`STANDARDS\`, `SKILL_creo_bit_level_anatomy.md`/`SKILL_creo_dependency_graph.md`/`SKILL_creo_entity_role_identification.md`/`SKILL_creo_reverse_engineering_toolkit.md`→`READ\`, `SKILL_creo_plmreader.md`→`PLM\`.

---

### 2. Python / Программирование (Папка Prog\ и команды)
Вход направления = эта секция.
- `Prog\SKILL_prog_python_standard.md` (стандарт расчетных скриптов: блоки, суффиксы единиц, аудит A1-A15) — **critical**.
- `Prog\SKILL_prog_python_fileexchange.md` (системный Python: файловый обмен между процессами — гонки писателя/читателя, атомарная запись `tmp`+`os.replace`, захват команды, карантин, poll vs события ОС; правило+граница+замер) — **high**.
- `Prog\SKILL_prog_tool_template.md` (шаблон инструмента дома: три руки CLI/GUI/визард, лог, настройки, README) — **critical**.
- `Python\SKILL_python_hidden_run.md` (стандарт тихого запуска: `start "" pythonw.exe`, UAC без окна cmd.exe, `CREATE_NO_WINDOW` в subprocess; самопроверка по 27 папкам — `checks.py:105–110`) — **critical**.
- `Prog\SKILL_prog_test_first_rule.md` (правило проверки на сыром ответе перед внедрением) — **critical**.
- `Prog\SKILL_prog_settings_audit.md` (аудит настроек: куда пишет и откуда читает программа) — **critical**.
- `Prog\SKILL_prog_tool_routing.md` (маршрутизация инструментов по намерениям) — **critical**.
- `Prog\SKILL_prog_count_files_template.md` (шаблон подсчета файлов/строк счетчиком) — **critical**.
- `Prog\SKILL_prog_agent_memory.md` (управление состоянием и памятью).
- `Prog\SKILL_prog_automated_validation.md` — **critical**, линтеры и автоматические гейты + **Этап 7 «Живая приёмка»** (живой инстанс, `N/N` UI-кнопок через Playwright, сквозной прогон CLI/API/HTTP/UI с негативными сценариями, гейт `home_log --gate --since --program`, `console.error == 0`, запрет сдачи при `errors >= 1`) — триггеры: **приёмка / тестирование программы / сдача владельцу / итоговый отчёт / живая проверка**.
- `Prog\SKILL_prog_code_parsing.md` (разбор кода через AST, без regex).
- `Prog\SKILL_prog_cursor_rules_format.md` (форматы правил IDE).
- `Prog\SKILL_prog_diff_and_apply.md` (применение патчей и диффов).
- `Prog\SKILL_prog_repo_mapping.md` (карта структуры репозитория).
- `Prog\SKILL_prog_unit_testing.md` (юнит-тесты на изолированных копиях).
- `Prog\SKILL_prog_calc_script_architecture.md` (архитектура расчетных скриптов).
- `Prog\SKILL_prog_agent_web_ui.md` — **high**, веб-витрина Агента v16: `api()` 401→`authExpired`,
  Master-Detail, визуальный редактор `settings.json`, `/plm/` ↔ `/`, `plm_chat_context`.
- `Prog\SKILL_prog_plm_nav.md` — **high**, PLM Navigator P0–P2: `/api/plm/*`, локальная БД vs `Z:`,
  FTS5 `plm_search`, `occurrences`, `compare`, `plm_top_assemblies`, §docx (stdlib zipfile/OOXML).
- **Указатели в `Prog\` (1 строка):** `crash\SKILL_editor_too_large.md`, `IDE\SKILL_ide_local_agent_cline.md`. (`Prog\SKILL_prog_agent_protocol.md` — теперь тело протокола агента, перенесено из корня.)
- **Команды запуска и консоли:** `Powershell\SKILL_powershell_index.md` (`SKILL_powershell_ps51_gotchas`, `SKILL_powershell_plm_reader_sync`), `Python\SKILL_python_index.md` (`SKILL_python_plm_reader_commands`).
- `IDE\SKILL_ide_PLAN_AUTO.md` (исполнение утверждённого плана: baseline + CR, паспорт пункта, маршрутизатор ошибок, антипетля, развилки А/Б, ревью кода, релизный чек-лист с evidence; дополнение к SKILL_ide_handover.md.)

---

### 3. Инженерные и Производство
- **Инженерные (`Инженерные\`):**
  - `Инженерные\SKILL_engineering_index.md` (вход направления).
  - `Инженерные\SKILL_engineering_materials_reference.md` (справочник материалов: стали, чугуны, цветные сплавы, пластики).
  - `Инженерные\SKILL_engineering_mechanics.md` (сопромат, динамика, усталость, устойчивость).
  - `Инженерные\SKILL_engineering_heat_hydraulics.md` (теплопередача, гидравлика, пневматика).
  - `Инженерные\SKILL_engineering_casting_hts_master.md` (мастер расчета литья в ХТС).
- **Производство:**
  - `Инженерные\SKILL_engineering_production_mirror.md` (производственный контур по срезам 1С: номенклатура, склад, входящие, запуск, отгрузки, расчет якоря и цикла).

---

### 4. PDF, Web, Интерфейсы и Спецнаправления
- **PDF (`PDF\`):** `PDF\SKILL_pdf_index.md` (вход), `PDF\SKILL_pdf_routine.md` (**critical**, вывод и обновление PDF чертежей), `PDF\SKILL_pdf_control.md` (**high**, контроль дублей и пар).
- **Web и Визия (`Web\`):** `Web\SKILL_web_index.md`, `SKILL_web_vision_limits.md` (границы чтения сайтов и изображений).
- **Окна GUI (`Prog\`):** `Prog\SKILL_prog_windows_gui.md` — **critical**, Tkinter-стандарт дома: `ui_common.make_root`/`minsize`, `Thread + root.after`, дизайн-константы, README/СТОП, `SettingsTable`, `result_tree` + `summary` (процент), `RulesEditor`, приёмка `design_check.py`/`win_check`.
- **Очистка сборок (`Ветерок\`):** `Ветерок\SKILL_veterok_index.md` (вход), `SKILL_veterok_postregen.md`, `SKILL_veterok_creoson_gotchas.md`, `SKILL_veterok_program.md`.
- **Архив B&W/ОКНА (урна):** `D:\AI\tmp\log\urn\repo_cleanup_2026-12-09\B&W\` и `...\ОКНА\` — исторические конспекты (плагины SMART*, 52 проверки SMARTUpdate, дизайн окон). Не руководство: взятое в развитие зафиксировано в `D:\AI\ЭСТАФЕТЫ\PLAN_AGENT_EVOLUTION.md`, живой стандарт окон — `Prog\SKILL_prog_windows_gui.md`.
- **Трейлы (`Трейлы\`):** `Трейлы\SKILL_trails_index.md` (журнал сессий Creo `TRAIL_JOURNAL.md`).
- **Локальные модели (узел `LLM\`, плоский):** `LLM\SKILL_llm_ollama_index.md` (**critical**, раннер Ollama), `LLM\SKILL_llm_ollama_answer_measurement.md`, `LLM\SKILL_llm_ollama_answer_vs_thinking.md`, `LLM\SKILL_llm_ollama_num_predict_for_reasoning_models.md`, `LLM\SKILL_llm_ollama_vram_orphan_runners.md`, `LLM\SKILL_llm_ollama_model_size_and_arch_selection.md`; Strata — `LLM\SKILL_llm_strata_index.md`, `LLM\SKILL_llm_strata_revive.md`. (Папки `OLAMA\` и `Strata\` ликвидированы 09.12.2026.)
- **Проектирование промптов (`PROMPT\`):** `PROMPT\SKILL_prompt_index.md` (указатель правил проектирования промптов); также `PROMPT\SKILL_prompt_rules_edit_loop_ai.md` (правила правки промптов/правил ИИ).
- **DPI-обход (`FENnotKVN\`):** `FENnotKVN\SKILL_fennotkvn_index.md` (архитектура 3 ОС, движки ciadpi/winws, формат strategies.json, маркер NEED_ENGINE_UPDATE); находки — `FENnotKVN\SKILL_fennotkvn_findings.md` (свободные туннели, поведение линии, аудит).

---

### 5. Общее (Core), Аудит и Автономный Агент
- **Ядро и управление (корень и `CORE\`):**
  - `CORE\SKILL_core_anti_hallucination.md`, `CORE\SKILL_core_edit_gotchas.md`, `CORE\SKILL_core_parallel_legs.md`, `IDE\SKILL_ide_local_agent_cline.md`, `IDE\SKILL_ide_subagent_orchestration.md`, `IDE\SKILL_ide_noga_health.md`, `IDE\SKILL_ide_handover.md` — **critical**.
  - `CORE\SKILL_CHARGE.md` и `CORE\SKILL_CHARGE_START.md` (автогенерируемая карта и стартовый набор).
  - `CORE\CULTURE_files.md`, `CORE\company_conventions.md`, `CORE\strategy.md`, `CORE\PASSPORT.md`, `CORE\AGENT_MAP.md`, `CORE\AGENT_WORK_MAP.md`, `CORE\BACKLOG_tools.md`, `CORE\SKILL_core_api.md` (**точка входа темы «API дома»**: API-слой подпрограмм — управление без скриптов через `api\in|out`, каркас свой у каждой программы; ссылка на API Creo — `Creo\API\`; панель Агента: реестр-контракт + serve-слой — внутри `CORE\AGENT_MAP.md`, транспорт `api\in|out` — `CORE\SKILL_core_api.md`; эталон каркаса UP-017 — `D:\AI\tools\agent\frame_reference.json` (группы A–E, CLI-мост, витрина `ui\subprograms.html`, ручки реестра 5+run/apply, честные статусы 401/403; headless-мост `prog_api_start`/`prog_host.py`, матрица `prog_bridge_matrix` — запуск любой программы без окна)).
- **Аудит (`AUDIT\`):**
  - `AUDIT\SKILL_audit_protocol.md` (правила аудита репозитория).
  - `AUDIT\SKILL_audit_program.md` (аудит программ дома: одна база, одни настройки, проверка ручек).
  - **Аудит мостов → `AUDIT\SKILL_audit_protocol.md` §7Б / `D:\AI\tools\AUDIT_PROGRAMM\check\bridge_check.py`** (Закон №7 «Четыре Моста»: CLI+API+HTTP+UI+README+smoke; `prog_bridge_matrix`).
- **Крахи и ошибки (`crash\`, `Ошибки\`):**
  - `crash\SKILL_crash_constitution.md` (правило вылетов, шаблоны), `crash\SKILL_crash_index.md` (навигатор по всем крах-скиллам), `crash\SKILL_crash_plan-loop-replan-no-exec.md` (указатель).
  - `Ошибки\SKILL_errors_index.md` (карта ошибок), `Ошибки\ERR_creoson.md`, `Ошибки\ERR_creoson_write_ops.md`.
- **Внешние шаблоны агентов (`agents\`):**
  - `agents\SKILL_authoring_standard.md`, `agents\rag-architect\SKILL_rag_architect.md`, `agents\skill-security-auditor\SKILL_skill_security_auditor.md`, `agents\zero-hallucination-coder\SKILL_zero_hallucination_coder.md`.
- **Для автономного Python-агента (не для Cline):**
  - `MANIFEST.md` (закон Python-агента), `AGENT_index.md` (вход агента), `Prog\SKILL_prog_agent_protocol.md` (формат `[TOOL]`/`[ANSWER]`).

---

## ЗОЛОТОЙ СТАНДАРТ НОВОГО СКИЛЛА

Каждый новый скилл `SKILL_<имя>.md` обязан следовать структуре:
1. **Паспорт (Passport):** шапка YAML (`name`, `system`, `description` с `Use when:`, `when`, `priority`, `date`).
2. **Домен (Domain):** к какому направлению относится.
3. **Привычки (Habits/Rules):** конкретные, однозначные правила работы без противоречий с `.clinerules`.
4. **Инструменты (Tools/Methods):** список методов, скриптов и команд, которые использует скилл.
5. **Крах-протокол (Crash-Protocol):** специфические ошибки и как их фиксировать.
6. **Проба (Probe):** как проверить, что скилл или инструмент работает (тесты/проверки).
7. **Указатель (Pointer):** если файл перенесен, по старому пути оставляется указатель в одну строку; дублирование тела запрещено.
8. **Связи (Related):** задать вопрос «знание из какого скилла **меняет решение здесь**?»; раздел связей появляется **только если ответ есть** (по наличию, не по квоте); предусловия и границы — в голове файла после паспорта, родственные — в хвосте. Формат и критерий — `agents\SKILL_authoring_standard.md`, «Паттерн 4» (не дублируется здесь).