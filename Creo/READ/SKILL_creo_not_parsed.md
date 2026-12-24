---
name: creo_not_parsed
system: Creo
description: "Use when: SKILL: ЧТО В CREO-ФАЙЛАХ НЕ РАЗОБРАНО (реестр «на потом»)"
when: SKILL, CREO-ФАЙЛАХ, РАЗОБРАНО, реестр, потом
date: 24.12.2026
---

# SKILL: ЧТО В CREO-ФАЙЛАХ **НЕ РАЗОБРАНО** (реестр «на потом»)

> **§182 в `Creo\SKILL_creo_grabli.md`** · реестр открытых заделов (30.10.2026)
> **Закон:** «не разобрано» ≠ «мусор» — это **отложенная работа**, а не отбрасывание.

## 🔴 РЕЕСТР НЕРАЗОБРАННОГО (по приоритету)

| # | Что | Где | Что известно | Что нужно |
|---|---|---|---|---|
| **1** | **`matrix`/`local_sys`** — ⚠️ OPEN | `ModelView#*` (`f9 04 04`, 16), `srf_array` (`f9 04 03`, 12) | `0x0F=1.0`, `0x18=0.0`; `envlp = f9 02 02` + **4 числа** (2 пары 3B/8B: coarse+fine, Δ≈2.7e-9); `outline = f9 02 03` + 6; **`i_points` = f9 XX YY 03 + packed-тройки = КООРДИНАТЫ** (z1: 84 числа = 28 точек (3051.126,423.432,528.280)…; **hdr = `f9 <owner_id varint> <cols>`**: `0x82 0x37`→owner 567, `0x12`→owner 18; count не нужен — поток self-delimited) | `0x78/0x10/0xE4/E5/E6` — OPEN; `#FeatDefsCmp.trf_arr` (`e2 32 ED`+8B) — путь к матрице сопряжений (read_asm_matrix) |
| **2** | **`outline` (2×3)** — ✅ ЗАКРЫТО (формат и смысл) | `BasicData`/`BasicText` (ключ `outline\x00`) | `f9 02 03` + 6 packed-чисел = (min_xyz,max_xyz) **габарит ТЕЛА в мм.** J-Link **VRML** (`creo_export.bat vrml`, 589 вершин) bbox×1000 = (−17.9,−24,−10)…(17.9,29.9,10) ≈ `outline6` (−18.54,−24,−10)…(18.53,31,10) в пределах допуска тесселяции | прежняя версия «outline ≠ bbox» была ошибкой: STEP-точки включают construction geometry; `outline6()` верен |
| **3** | **`view_id` / `page_id`** — ⚠️ структура ✅ | `BasicData` (first_view_id), `ModelView#*`/`page_id` | `page_id → orig_page_id, saved_pro_dls, eye, matrix, position, view_angle, focal_len, explode_state …`; `view_id` = `first_view_id` | значения packed; таблица листов ещё не сведена |
| **4** | **`first_instr_ptr`** — ❌ НЕТ ДАННЫХ (15.12.2026) | `.mfg` Creo 13 | в боевых `gr42.mfg` (1,39 МБ) и `m2556.mfg` (762 КБ) ключа **`first_instr_ptr` НЕТ** (0 вхождений); секция `Manufacturing` = ND-блок (шапка `#ND:0:Model_L01`), `nd_id/tool_id/img_id` — внутри неё | ЧПУ-цепочка в Creo 13 идёт не этим ключом; искать в `.mfg` старого формата / через `Manufacturing`-блок |
| **5** | **`simp_rep_id`** — ⚠️ структура ✅ | `.asm`/`.prt` (`simp_rep`) | `chg_param_arr → feat_id/feat_type → name → sym_props_arr → props_attr → PRO_MP_*` | значения packed; `SimpRepArray` — список id |
| **6** | **`explode_state`** — ⚠️ структура ✅ | `.asm`/`.prt` | `model_cosm_rev_num, zone_id, named_orient, named_all_state_id, is_active, current_model_outline, saved_model_outline, saved_model_scale, use_saved_model_info, lock_saved_model_info, p_import_data` | смещения — packed-числа |
| **7** | **`nd_id` / `nd_sub_type` / `fc_id` / `fc_sub_type`** — ⚠️ структура ✅ | `.mfg` (`gr42`) | `nd_id, nd_sub_type, coord → 3 packed, fc_ids → массив [0,1,3,4], el_ids → массив, mesh_data_geom_infs → geom_idx/uvs/edge_infs`; в `gr42` `nd_id=0`, `nd_sub_type=0` | типы траекторий/подач (значения — packed) |
| **8** | **`cg` / `inertia` / `eps`** — ✅ ЗАКРЫТО 15.12.2026 (7-байт) | `simp_rep`, `mass_prop` (`e3 32 [tag][6 байт] f7 14`) | **формула:** `top = 0x3E + (tag−0x23)//5`, только для тегов **0x23/0x28/0x2D** (16.12.2026: иначе 0xE3 даёт мусор 3.6e184 — z1.prt; в `mass_value` добавлен фильтр 1e-12<|v|<1e12) | J-Link эталон — ТОЧНОЕ совпадение: g4751 M=0.054731459399330790 V=6998.9078515768270 A=3251.4624954570140; g8922 M=0.089199957833190960 V=11350.039169511509; asm M=0.14393141723252170 V=18348.947021088334. `cg` = `e0 02 cg 00 f8 03` + 3 числа; `inertia` = `f9 03 03` 9 чисел (read_core §14) |
| **9** | **`img_id` / `imc_id`** — ⚠️ структура ✅ | `.mfg` | `img_id(0) → input_geoms → geom_signature (eb+8), input_cntrs → cntr_signature`; `imc_id(0) → type_signature, objt_signature, size_signature, outpt_mesh_datas` | превью инструмента (в боевых — 0, пусто) |
| **10** | **`stn_un` / `tool_un` / `ref_csys_id`** — ⚠️ структура ✅ | `.mfg` | `stn_un(0), tool_un(0), perm_disp(12), ref_csys_id (packed), mdl_status_ptr, revnum_ptr, dep_id` | позиция инструмента/привязка (значения packed) |
| **11** | **`CsysArray`** — ⚠️ частично | `.asm` | `PRO_MP_CSYS` в mass-паспорте; локальные СК — `local_sys` в `FeatDefs` | СК сборки (базовые точки) |
| **12** | **`Xsections`** — ⚠️ структура ✅ | `.asm`/`.prt` | `xsec_data, xsec_geom`; `xsec_lead_data → lead_id, interf_xsec, lead_xsec_regen_cnt`; `mdl_xsec_list → id, type, faceted_rep_id, revnum, plane_id, feat_id, quilt_id` | значения packed |
| **13** | **`PipeInfos`** — ✅ структура (15.12.2026) | `.prt` (`a2pipe.prt`, 347 КБ) | 43 Б = метаданные файла: `Creo <ver>`, имя модели (`A2-PIPE.PRT`), `USER`, ID, `hostname` (`frezer-4`); не геометрия труб | трубопроводы искать в `Piping`-секциях `.asm` |
| **14** | **`FamilyInf`** — ⚠️ структура ✅ | все | `Sld_FamilyInfo → drv_tbl_ptr, prt_type, gen_objname, object_type, name, simpl_rep, inherit_rep, p_foreign_source, ext, long_name`; в oring — текстовая таблица чисел | таблица исполнений: `info_values` — блоки `f8 1b` (g4751 31: M10…M100; g7805 41) + имена; порядок блок↔имя вероятен, не доказан |
| **15** | **`Notes`** — ✅ структура | все | `Notes → Sld_Notes → notes → [packed len] → текст` (в g4751 пусто, далее `#\n#FamilyInf`) | читать текст примечаний |
| **16** | **`S2D000N`** — ✅ структура | все | `name(S2D0001), segtab_ptr, type, dir, pointid, cntrid, arcorient, verhor, radius, radius2, ext_id, gen_info, ent_spec_data(null_ptr), known_ent_info, attr`; читатель `creo_read.section_fields(raw, b"S2D0001")` | связь вид ↔ `view_id` (packed) |
| **17** | **`GUID-имена`** (`CB2A03C66FF65C33…DRW`) | `.drw` | в `c8m_shkiv.drw` (368 КБ) hex-имена 16–32 симв. **не найдены** (0 совпадений regex) | не подтверждено; искать в `*.drw` с внешними ссылками |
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
