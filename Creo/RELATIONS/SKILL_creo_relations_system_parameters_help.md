---
name: creo_relations_system_parameters_help
system: Creo
description: Use when: системные параметры Creo 13 в уравнениях — массовые свойства (PRO_MP_*, PTC_MASS_DENSITY), параметры материала, листового металла (SMT_*), чертежные системные параметры и правила доступа (read-only, нельзя управлять значениями). Справочник по русской справке CREO13; правила закона не пересказывает.
when: системные параметры, pro_mp, mass properties, PTC_MASS_DENSITY, PTC_MASTER_MATERIAL, SMT_THICKNESS, Y-фактор, параметры чертежа, &sheet_number, доступ к системным параметрам в уравнениях
priority: high
date: 15.12.2026
executor: Kilo
---

# СИСТЕМНЫЕ ПАРАМЕТРЫ CREO 13 — СПРАВОЧНИК (по русской справке)

Источники: `russian\fundamentals\fundamentals\` (`Using_Parameter_Symbols_in_Relations.html`, `relation_func_to_query_parameter.html`), `russian\model-based_definition\` (`reported_and_alternate_mass_property_parameters.html`, `about_working_with_mass_property_parameters.html`, `Allowable_Model_Parameters.html`), `russian\detail\` (`System_Parameters_for_Drawings.html`, `Material_Parameters_for_Drawings.html`), `russian\sheetmetal\` (`About_Sheet_Metal_Parameters.html`). Все цитаты — свежие (15.12.2026), счётчик имён `pro_*` по всей русской справке: **132 уникальных** (15 949 HTML-файлов).

## Оглавление
- [Что такое системный параметр](#определение)
- [Массовые свойства PRO_MP_*](#mass)
- [Материал](#material)
- [Листовой металл SMT_*](#smt)
- [Чертежные](#drawings)
- [Правила доступа](#доступ)

<a id="определение"></a>
## Что такое системный параметр

ФАКТ (`Terminology_Used_in_Relations_and_Parameters.html`): «Системные параметры — параметры, определяемые системой, например параметр массовых свойств. Эти параметры, как правило, доступны только для чтения. Пользователи могут использовать их в уравнениях, но не могут управлять их значениями.»
Резервируемые системой: `PI` = 3.14159 (значение изменить невозможно), `G` = 9.8 м/с².

<a id="mass"></a>
## Массовые свойства PRO_MP_*

`reported_and_alternate_mass_property_parameters.html` — таблица «отчётные (системные) / расширенные отчётные / альтернативные (назначенные пользователем)», типы:

| Отчётный | Альтернативный | Тип | Смысл |
|---|---|---|---|
| `PRO_MP_SOURCE` | — | строка | источник отчёта: GEOMETRY, PARAMETERS, FILE, FULLY ASSIGNED |
| `PRO_MP_DENSITY` | `PRO_MP_ALT_DENSITY` | вещественное | плотность модели |
| `PRO_MP_MASS` | `PRO_MP_ALT_MASS` | вещественное | масса |
| `PRO_MP_VOLUME` | `PRO_MP_ALT_VOLUME` | вещественное | объём |
| `PRO_MP_AREA` | `PRO_MP_ALT_AREA` | вещественное | площадь |
| `PRO_MP_COGX/Y/Z` | `PRO_MP_ALT_COGX/Y/Z` | вещественное | центр тяжести |
| `PRO_MP_IXX/IYY/IZZ/IXZ/IYZ/IXY` | `PRO_MP_ALT_*` | вещественное | моменты инерции |
| `PRO_MP_CSYS` | `PRO_MP_ALT_CSYS` | строка | система координат альтернативных значений |
| `PRO_MP_INERTIA_ORIGIN` | `PRO_MP_ALT_INERTIA_ORIGIN` | строка | начало для альтернативных моментов |
| `PRO_MP_TRF_11..43` | — | вещественное | преобразование CSYS к системе по умолчанию |

Плотность материала: `PTC_MASS_DENSITY` (`about_working_with_mass_property_parameters.html`): «При редактировании плотности материала значение этого параметра обновляется»; для сборки/детали/тела — `PRO_MP_ALT_DENSITY`; отчёт по модели — `PRO_MP_DENSITY` (для разных материалов — средняя плотность). Унаследованный `MP_DENSITY` — legacy ( Creo 7.0+ рекомендуется `PTC_MASS_DENSITY`).
Отчёт пишется в `objectname.m_p`; «Нельзя изменять значения параметров отчетности; они получаются из последнего сгенерированного отчёта». Чтобы альтернативные значения попали в отчёт: `PRO_MP_SOURCE` = PARAMETERS или ASSIGNED и опция `mass_property_calculate = automatic`, затем регенерация; `mp_calc_level = all_models` — сводки компонентов и тел.

<a id="material"></a>
## Материал

`Material_Parameters_for_Drawings.html`: `PTC_YOUNG_MODULUS`, `PTC_POISSON_RATIO`, `PTC_MASS_DENSITY`, `PTC_THERMAL_EXPANSION_COEF`, `PTC_TENSILE_ULTIMATE_STRESS`, `PTC_COMPR_ULTIMATE_STRESS`, `PTC_SHEAR_ULTIMATE_STRESS`, `PTC_THERMAL_CONDUCTIVITY`, `PTC_SPECIFIC_HEAT`, `PTC_HARDNESS`, `PTC_HARDNESS_TYPE`, `PTC_CONDITION`, `PTC_INITIAL_BEND_Y_FACTOR`, `PTC_BEND_TABLE`, `PTC_MATERIAL_DESCRIPTION`, `PTC_MATERIAL_NAME`, `PTC_REPORTED_MATERIAL`.
«В Creo Parametric 7.0 и более поздних версий необходимо использовать параметр материала `PTC_REPORTED_MATERIAL` для отчёта о материалах в гибких областях данных — вместо `PTC_MATERIAL_NAME`»; для нескольких материалов результат зависит от `ptc_reported_material_in_region`.
`Allowable_Model_Parameters.html` (Creo Intelligent Fastener, без платной лицензии только этот перечень): `PTC_MASTER_MATERIAL`, `PTC_ASSIGNED_MATERIAL`, `PTC_REPORTED_MATERIAL`, `PTC_WM_*`, `PTC_UNITS_LENGTH/MASS/FORCE/TIME/TEMPERATURE/SYSTEM_TYPE`, `PDMREV`, `PDMDB`, `PDMRL`, `PROI_*`, `MODEL_CHECK`, `MC_ERRORS`, `MC_CONFIG`, `MC_MODE`, `PRO_MP_ALT_DENSITY`.

<a id="smt"></a>
## Листовой металл (SMT_*)

`About_Sheet_Metal_Parameters.html` (CREO13): «начиная с Creo Parametric версии 11.0.0.0, параметры листовой детали — это системные параметры, которые соответствуют единицам измерения детали. Нельзя изменить единицы измерения системных параметров, но эти единицы обновляются при изменении единиц измерения детали». Исключения: «параметры листовых деталей можно добавлять к твердотельным деталям или твёрдым телам — новые параметры станут системными»; «если параметры не заблокированы, можно удалить параметры листовых деталей»; «параметры тела листовой детали блокируются деталью, если тело связано с деталью».
Опции: `smt_drive_tools_by_parameters`, `smt_drive_bend_by_parameters` (вторая требует `smt_drive_tools_by_parameters = yes`).
Ключевые параметры (деталь / тело): `SMT_THICKNESS`, `SMT_PART_BEND_ALLOWANCE_FACTOR` / `SMT_BEND_ALLOWANCE_FACTOR`, `SMT_PART_BEND_ALLOW_FACTOR_TYPE` / `SMT_BEND_ALLOW_FACTOR_TYPE` (К-фактор / Y-фактор), `SMT_PART_BEND_TABLE_NAME` / `SMT_BEND_TABLE_NAME`, `SMT_DFLT_BEND_RADIUS`, `SMT_DFLT_RADIUS_SIDE`, `SMT_DFLT_BEND_ANGLE`, `SMT_DFLT_CRNR_REL_TYPE`, `SMT_DFLT_CRNR_REL_WIDTH`, `SMT_DFLT_CRNR_REL_DEPTH_TYPE`, `SMT_DFLT_CRNR_REL_DEPTH`, `SMT_DFLT_BEND_REL_TYPE`.
Каталоги: `pro_sheet_met_dir`, `pro_smt_params_dir`, `pro_mf_tprm_dir` (параметры инструмента), `pro_mf_param_dir`.

<a id="drawings"></a>
## Чертежные системные параметры

`System_Parameters_for_Drawings.html`: `&d#`, `&ad#`, `&rd#`, `&p#`, `&g#` (геометрический допуск), `&<param_name>`, `&sheet_number`, `&sheet_name`, `&dwg_name`, `&model_name`, `&format`, `&dtm_name`, `&det_scale`, `&linear_tol_0_0`, `&angular_tol_0_0`; привязки заметки: `&<param_name>:att_cmp`, `:att_edge`, `:att_feat`, `:att_mdl`, `:att_body`, `:att_pipe_bend`, `:att_spool`, `:EID_<edge_name>`, `:FID_<feat_ID>`, `:SID_<surface_name>`.
`&det_scale` «нельзя использовать в заметке чертежа»; `&dtm_name` — «доступно только для чтения».

<a id="доступ"></a>
## Правила доступа

- Системные параметры — read-only для уравнений; значения можно задать только в окне `Инструменты > Параметры` (или через альтернативные/назначенные значения) и «используются во всех моделях в текущей сессии» (`Using_Parameter_Symbols_in_Relations.html`).
- В таблицу семейства системный параметр добавляется как объект (`To_Add_System_Parameters_to_a_Family_Table.html`): `PTC_MASTER_MATERIAL`, `PTC_ASSIGNED_MATERIAL` (для тела: Look In → Body).
- Столбцы массовых свойств показываются в таблице семейства настройкой Show System Mass Properties (`to_display_system_mass_prop_in_family_table.html`).
- Природа параметров — `STANDARDS\SKILL_creo_parameters_guide.md`; байтовый формат — `READ\SKILL_creo_read_relations_family.md` (формат ≠ содержание помощи).
