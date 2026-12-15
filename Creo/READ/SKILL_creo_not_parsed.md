# SKILL: ЧТО В CREO-ФАЙЛАХ **НЕ РАЗОБРАНО** (реестр «на потом»)

> **§182 в `Creo\SKILL_creo_grabli.md`** · реестр открытых заделов (30.10.2026)
> **Закон:** «не разобрано» ≠ «мусор» — это **отложенная работа**, а не отбрасывание.

## 🔴 РЕЕСТР НЕРАЗОБРАННОГО (по приоритету)

| # | Что | Где | Что известно | Что нужно |
|---|---|---|---|---|
| **1** | **`matrix` (4×4)** — ⚠️ частично | `ModelView#*` (`.prt`/`.asm`), `DwgData` (`.drw`) | запись = `f9 04 04` + **16 слотов**, затем `e0`-строка имени (`local_sys`, `model2world`, `world_matrix`); у чертежа `@21e7a` читаются осмысленные пары (0, −0.015, 0, −0.329) | **раскрыть теги `0x18`/`0x78`/`0x0f`** (15.12.2026: не входят в `read_creo_num`, сырые double/float — мусор); нужен эталон J-Link |
| **2** | **`outline` (2×3)** — ✅ ЗАКРЫТО 15.12.2026 | `BasicData`/`BasicText` (ключ `outline\x00`) | `f9 02 03` + **6 packed-чисел** (`read_creo_num`): (min_x,min_y,min_z, max_x,max_y,max_z) | читатель `creo_read.outline6()`; замер: `g4751.prt` → (−18.54,−24,−10)…(18.53,30.99,10); `gost_bolt_vzm.asm` → (−10,−18.54,−36.99)…(172.1,18.53,30) |
| **3** | **`view_id` / `page_id`** — ⚠️ структура ✅ | `BasicData` (first_view_id), `ModelView#*`/`page_id` | `page_id → orig_page_id, saved_pro_dls, eye, matrix, position, view_angle, focal_len, explode_state …`; `view_id` = `first_view_id` | значения packed; таблица листов ещё не сведена |
| **4** | **`first_instr_ptr`** | `.mfg` | указатель | пройти цепочку → **ЧПУ-инструкции** (операции по порядку) |
| **5** | **`simp_rep_id`** — ⚠️ структура ✅ | `.asm`/`.prt` (`simp_rep`) | `chg_param_arr → feat_id/feat_type → name → sym_props_arr → props_attr → PRO_MP_*` | значения packed; `SimpRepArray` — список id |
| **6** | **`explode_state`** — ⚠️ структура ✅ | `.asm`/`.prt` | `model_cosm_rev_num, zone_id, named_orient, named_all_state_id, is_active, current_model_outline, saved_model_outline, saved_model_scale, use_saved_model_info, lock_saved_model_info, p_import_data` | смещения — packed-числа |
| **7** | **`nd_id` / `nd_sub_type` / `fc_id` / `fc_sub_type`** | `.mfg` | числа | **типы траекторий/подач ЧПУ** (числовые!) |
| **8** | **`cg` / `inertia` / `eps`** — ⚠️ поля ✅ | `simp_rep`, `mass_prop` | `simp_rep` даёт 27 полей: `PRO_MP_COGX/Y/Z`, `PRO_MP_IXX..IZZ`, `PRO_MP_I`, `PRO_MP_INERTIA_ORIGIN`, `PRO_MP_CSYS`, `PRO_MP_TRF_11..TRF_43`, `MASS/VOLUME/AREA/DENSITY`; читатель `creo_read.simp_rep_props()` | значения — 7-байт packed (схема mass_double) |
| **9** | **`img_id` / `imc_id`** | `.mfg` | ID изображения | **превью инструмента** (картинка) |
| **10** | **`stn_un` / `tool_un` / `ref_csys_id`** | `.mfg` | ID | позиция инструмента, привязка |
| **11** | **`CsysArray`** — ⚠️ частично | `.asm` | `PRO_MP_CSYS` в mass-паспорте; локальные СК — `local_sys` в `FeatDefs` | СК сборки (базовые точки) |
| **12** | **`Xsections`** — ⚠️ структура ✅ | `.asm`/`.prt` | `xsec_data, xsec_geom`; `xsec_lead_data → lead_id, interf_xsec, lead_xsec_regen_cnt`; `mdl_xsec_list → id, type, faceted_rep_id, revnum, plane_id, feat_id, quilt_id` | значения packed |
| **13** | **`PipeInfos`** | `.asm` | 99 Б | трубопроводы (структура не выведена) |
| **14** | **`FamilyInf`** — ⚠️ структура ✅ | все | `Sld_FamilyInfo → drv_tbl_ptr, prt_type, gen_objname, object_type, name, simpl_rep, inherit_rep, p_foreign_source, ext, long_name`; в oring — текстовая таблица чисел | таблица исполнений (packed-ячейки) |
| **15** | **`Notes`** — ✅ структура | все | `Notes → Sld_Notes → notes → [packed len] → текст` (в g4751 пусто, далее `#\n#FamilyInf`) | читать текст примечаний |
| **16** | **`S2D000N`** — ✅ структура | все | `name(S2D0001), segtab_ptr, type, dir, pointid, cntrid, arcorient, verhor, radius, radius2, ext_id, gen_info, ent_spec_data(null_ptr), known_ent_info, attr`; читатель `creo_read.section_fields(raw, b"S2D0001")` | связь вид ↔ `view_id` (packed) |
| **17** | **`GUID-имена`** (`CB2A03C66FF65C33…DRW`) | `.drw` | внутренние | разобрать (когда используются) |
| **18** | **`name` / `uniq_name`** — ⚠️ структура ✅ | все | `attr, uniq_name, asm_map_sys, time_stamp, vis_revnum, invis_revnum, comp_pos_revnum, gen_comp_revnum, inst_comp_revnum, geom_own_tbl, mech_connections, num_mech_connections` | когда заполняются |

## 📌 ПРАВИЛА РАБОТЫ С ЭТИМ РЕЕСТРОМ
```
1. НИЧЕГО не отбрасывать: всё — в `unknown_fields` (уже собирается: 3013 полей!).
2. Разобрал пункт → УБРАТЬ из реестра + добавить читатель в сканер.
3. Приоритет: ①-② (положение/габариты — нужны ПЛМ) → ⑧ (физика) → ④⑦ (ЧПУ).
4. Проверять ТОЛЬКО сверкой с эталоном (Creo/J-Link), не подбором.
```

## 🎯 ЧТО ЭТО ДАЁТ (потенциал)
| Пункт | Ценность для ПЛМ |
|---|---|
| **matrix** | **сборка**: где какая деталь стоит (3D-положение!) |
| **outline** | **габариты** деталей (упаковка, транспорт) |
| **cg/inertia** | **физика** (расчёт, балансировка) |
| **ЧПУ (4,7)** | **технология**: операции, траектории, инструменты |
| **Xsections** | **чертёж**: сечения |
| **FamilyInf** | **исполнения** (типоразмеры) |
