---
name: creo_raw_reader
system: Creo
description: "Use when: SKILL: Creo Raw Reader (Чтение «в лоб»)"
when: SKILL, Creo, Reader, Чтение
date: 24.12.2026
---

# SKILL: Creo Raw Reader (Чтение «в лоб»)

**Статус:** В разработке (Прорыв достигнут, детализация не завершена).
**Направление:** Парсинг CAD-данных (Creo) без установленного ПО.

## 0. КАК ВЫЗВАТЬ (владелец, 15.10.2026) — ОБЯЗАТЕЛЬНО ПРОЧИТАТЬ ПЕРЕД ИСПОЛЬЗОВАНИЕМ

> 🔴 **`creo_read.py` — это БИБЛИОТЕКА, а не CLI-скрипт.** Прямой запуск
> `python creo_read.py <файл>` **МОЛЧИТ** (в файле нет блока `__main__`) — это НЕ ошибка, это норма.
> Правильный способ — **импорт**:

```powershell
# ПРАВИЛЬНО: вызов СКРИПТОМ-ФАЙЛОМ (закон дома §4.5 запрещает `python -c`).
# 1) создать свой скрипт (в песочнице, напр. D:\AI\PROBA\creo_call.py):
#      import sys, pprint
#      sys.path.insert(0, r'D:\AI\tools\agent\plm_reader')
#      import creo_read
#      pprint.pprint(creo_read.passport(r'D:\AI\PROBA\models\00080-03.prt'))
# 2) запустить:
python -X utf8 "D:\AI\PROBA\creo_call.py"
```

**ЗАПРЕЩЕНО:**
- `python creo_read.py <файл>` — библиотека без `__main__`, вывод молчит = ложный «НЕТ ДАННЫХ»;
- `python -c "..."` — закон дома §4.5 запрещает инлайн-запуск Python в консоли.
  (23.11.2026: старая редакция этого скилла требовала именно `python -c` — прямая коллизия с законом; исправлено.)
**Файл:** `D:\AI\tools\agent\plm_reader\creo_read.py` (общая библиотека дома; также вложена в `plm_reader`, `batch_params`).
**Ключевые функции:** `passport(path)` — паспорт изделия (материал, размер, ревизия, автор, дата);
`parse_toc`, `params`, `real`, `last_hist`, `names`, `role`.
**Проверено 15.10.2026:** `passport('PROBA\models\00080-03.prt')` → `material=PTC_SYSTEM_MTRL_PROPS, size=61414, rev=114, author=KAMESH, revdate=05.01.24 10:15`. *(исторический пример, файла может не быть)*
**Владелец:** способ вызова инструмента — **ВСЕГДА в скилле**, иначе модель вызывает его наугад.

## 0б. ПРОВЕРКА ВЫПОЛНЕНИЯ (эталон) — добавлено 23.11.2026

> 🔴 **Прочитал скилл ≠ выполнил задачу.** После вызова `passport()` сверь ВЫВОД с эталоном дома:

| поле | эталон для `D:\AI\PROBA\models\00080-03.prt` *(исторический пример, файла может не быть)* |
|---|---|
| size | 61414 |
| material | PTC_SYSTEM_MTRL_PROPS |
| rev | 114 |
| author | KAMESH |
| revdate | 05.01.24 10:15 |

- совпало **5/5** — задача выполнена, приведи значения;
- не совпало — назови, что именно не совпало: `НЕТ ДАННЫХ: <поле>`, а не пересказывай метод;
- **пересказ метода без вызова инструмента = задача НЕ выполнена** (стенд ставит за это `READ_ONLY`).

Регресс инструмента после релизов `plm_reader`: запустить `python -X utf8 D:\AI\tools\agent_settings\tmp\run_2026-11-23\selftest_creo.py`
→ ожидается `CURRENT | ETALON match: {'rev': True, 'author': True, 'revdate': True, 'material': True, 'size': True}`.
История: `passport()` был потерян в `f3fcfb4` (Release V181, 16.11.2026) и возвращён 23.11.2026.

## 0в. ИЗВЛЕЧЕНИЕ СТРУКТУР (15.12.2026) — `record_numbers` / `section_fields` / `simp_rep_props`

```python
import sys
sys.path.insert(0, r"D:\AI\tools\plm_reader")   # 15.12.2026: каталог переехал agent\plm_reader -> plm_reader
import creo_read
raw = creo_read.read(r"D:\AI\PROBA\...\g4751.prt")
creo_read.outline6(raw)                      # (min_xyz, max_xyz): f9 02 03 + 6 packed-чисел
creo_read.section_fields(raw, b"page_id")    # ['orig_page_id','saved_pro_dls','eye','matrix','position',...]
creo_read.section_fields(raw, b"S2D0001")    # ['segtab_ptr','type','dir','pointid','cntrid','arcorient',...]
creo_read.simp_rep_props(raw)                # ['PRO_MP_AREA','PRO_MP_COGX',...,'PRO_MP_TRF_43']
```
- `outline6` — читает, где числа в тегах `read_creo_num`; у `g8922.prt`/`.drw` первое число — тег `0x18` (не раскрыт).
- `section_fields(raw, anchor)` — упорядоченные текстовые ключи структуры после якоря (e0-строки), ≤40.
- `simp_rep_props` — массовый паспорт из `simp_rep` (27 полей в `.asm`: COG/IXX..IZZ/TRF/MASS/VOLUME).
- `.mfg` (15.12.2026): секция `Manufacturing` = `#ND:0:Model_L01` + высокоэнтропийный ND-блок
  (общая шапка у разных файлов `54a96108ff0c…`, ent 7,0–7,3, zlib-ratio 0,53–0,64, стандартные декодеры **не берут**);
  ключа `first_instr_ptr` в боевых `.mfg` Creo 13 нет; `nd_id/img_id/stn_un/tool_un` = 0.
- **ТЕГИ ЧИСЕЛ (15.12.2026, known-plaintext):** `0x0F = 1.0`, `0x18 = 0.0` — **однобайтовые** константы.
  Доказано identity `PRO_MP_TRF_11..TRF_43` (диагональ = `0f`, вне = `18`) на `g4751`/`g8922`/`gost_bolt_vzm`;
  после правки `read_creo_num()` `outline6()` читает **3/3** (`g8922` → (0,−13.5,−13.5)…(0,13.5,13.5)).
  `0x78`/`0x10`/`0xE6` — **не раскрыты**; консилиум DeepSeek (10 раундов, 15.12.2026): `0x78` — не длина и не 7-байт;
  `local_sys = f9 04 03 + 12 чисел` (3×4; `2f 28 00`=12.0), `envlp = f9 02 02 + 6`, `outline = f9 02 03 + 6`;
  `matrix` OPEN до полного `srf_array` row с известной СК.
- **7-байтные значения (15.12.2026):** `e3 32 [tag][6 байт] f7 14` -> `top = 0x3E + (tag−0x23)//5`,
  value = `struct('>d', [top][body6][00])`; при `tag==0xF7` пропустить 2 байта (`f7 20`).
  Доказано: `mass/(density·volume)=1.000000000` (g4751, g8922); читатель `creo_read.mass_value()`.
- **3D по файлу:** `SolidPrimdata` **есть в TOC** (`SolidPrimdata 3909 1ac`), но `parse_toc` её ПРОПУСКАЕТ
  (TOC-строки с доп. полями — баг парсера). Блок 428 Б не double/float (zlib/lzma/gzip/xz НЕ распаковывают).
  Строка `srf_array`: `geom_id, geom_type, feat_id, orient, boundary_type, next_geom_ptr, envlp, outline, local_sys`.

## 0д. J-LINK ЭТАЛОНЫ (15.12.2026) — `D:\AI\tools\agent\creo_export\`

```
mass_probe.bat MODEL [MODEL...]   # Creo стартует сам; печатает MASS/VOLUME/AREA (%.17g)
creo_export.bat step MODEL out    # B-rep STEP (текст); STL -> XToolkitNotFound на этой лицензии
```
Эталон масс (точное совпадение с `mass_value()`):
- g4751: M=0.054731459399330790 V=6998.9078515768270 A=3251.4624954570140
- g8922: M=0.089199957833190960 V=11350.039169511509 A=4322.1744870997060
- gost_bolt_vzm.asm: M=0.14393141723252170 V=18348.947021088334 A=7573.6369825567200
- G4751_OTV в `plm_reader.db` (V=23627) — **ДРУГОЙ объект**, не g4751.prt.

**`outline6` ≈ bbox тела (мм) — подтверждено VRML:** `creo_export.bat vrml` даёт mesh (g4751: 589 вершин, 12 IndexedFaceSet); bbox VRML×1000 = (−17.9,−24,−10)…(17.9,29.9,10) ≈ `outline6`. STEP-точки включают construction geometry (bbox шире) — для сверки тесселяции брать VRML, не STEP. STL недоступен (XToolkitNotFound).
- **3D по файлу (рабочий путь):** `vrml` → parse `point[...]` + `coordIndex[...]` → **OBJ** (`g4751.obj`: 589 вершин, 830 треугольников).
- **Прямая расшифровка геометрии из байтов НЕ доказана:** 3-байтовые коды (`0x2F/0x48`) VRML-координат найдены в файле только 86 раз (BasicData/SolidPersistTable), троек подряд — 0; `SolidPrimdata` — разреженные tagged-записи.
Для габарита тела — STEP. Модели для J-Link копировать в ASCII-путь (`D:\AI\PROBA\jlink`): кириллица в аргументах запрещена (§4.5).
- **STEP → placements (эталон матриц):** в STEP сборки искать `AXIS2_PLACEMENT_3D('',#p,#z,#x)`; point = origin, DIRECTION = оси.
  Для `gost_bolt_vzm.stp`: 99 placements, origins (0,−24,0), (0,−49.5,0), (0,−2.994927,0), оси ±1 — сверять с `f9 04 04`.
- **`parse_toc` FIX (15.12.2026):** второй регексп для TOC-строк с доп. полями (`SolidPrimdata 3909 1ac 2a0 1911 a 1 afb7 f9eb`).
  Теперь секций 53 (было 44), `SolidPrimdata` = (14601, 428) в `g4751.prt`, `BasicData` не изменился.
- `PipeInfos` (`.prt`) = 43 Б метаданных: версия Creo, имя модели, USER, hostname.

## 0е. ПАСПОРТ ВОССТАНОВЛЕНИЯ ДЕКОДЕРА

Восстановление `creo_read.py` — в отдельном справочнике: **`SKILL_creo_recovery_passport.md`**
(формулы чисел, регекспы TOC, сигнатуры 34 функций, эталоны самопроверки).

## 0ж. АВТОНОМНАЯ ГЕОМЕТРИЯ БЕЗ CREO (прорыв 16.12.2026, z1.prt/z2.prt)

**Координаты точек читаются!** `i_points`/`i_pnts` (в записях поверхностей):
```
заголовок: f9 XX YY 03   (03 = размерность 3; XX/YY — НЕ count, формула OPEN)
далее    : поток packed-чисел read_creo_num до следующего 0xE0-поля
точки    : nums[i:i+3]
```
Пример z1.prt: `i_points @2645c hdr=f9 82 37 03` → 84 числа = 28 точек
`(3051.126, 423.432, 528.280) (3051.046, 423.182, 529.193) …` (мм, модель в сборке).
`i_pnts` заголовки: `f9 04 03`, `f9 02 03`, `f9 05 03`, `f9 03 03`.

**Параметрические поверхности — `srf_prim_ptr(<type>)`** (z1: plane 3, cylinder 3, splsrf 2,
ruled_srf 2, tab_cyl 2, torus 1, fillet_srf 1, cone 1):
- `cylinder`: `local_sys (f9 04 03)` → `e0 02 'radius' 00` → `2f 00 00` (=2.0);
- `torus`: `radius1` (0x18=0.0), `radius2` (0x0f=1.0);
- `ruled_srf`: `height` (0x18), `curve_1(spline)`, `tan_cond`, `i_pnts f9 02 03`;
- `splsrf`: `tan_cond`, `i_points f9 82 37 03`;
- `fillet_srf`: `pnt_spline`, `flip` (0x01), `tan_cond`, `i_pnts f9 04 03`.

**envlp** = `f9 02 02` + **4 числа** (2 пары «coarse 3B + fine 8B», Δ≈2.7e-9), **outline** = `f9 02 03` + 6.
**VisibGeom** у боевых деталей огромна (z1 35,4 МБ; z2 48,1 МБ) и содержит `ldr_paths`, текст
аннотаций (UTF-8), затем геометрию; `SolidPrimdata` — тесселяция (3,5–4,2 КБ), кодеки не берут.
**3D искать только в `.prt`/`.asm`** (в `.drw` геометрии нет — слово владельца).

**parse_toc фикс:** TOC-`length` может быть завышена (read_core §25) — реальная граница секции =
следующий offset; `parse_toc` теперь урезает длины (off не меняет).

**Функции-экстракторы (`creo_read.py`, 16.12.2026):**
```python
creo_read.i_point_lines(raw)  # [[(x,y,z),...], ...] — полилинии сплайнов (z1: 28 и 26 точек, мм)
creo_read.ipoints_meta(raw)   # [(owner_id, cols, pts)]: header f9 <owner_id varint> <cols>; count НЕ нужен
                              # (self-delimited). z1: owner 567 (28 pts) и 4680 (26); g4751: owner 18 (1 pt)
creo_read.srf_prims(raw)      # [(type, radius_hex, height_hex)] — plane/cylinder/torus/ruled_srf/...
creo_read.mass_value(raw,key) # 7-байт, только теги 0x23/0x28/0x2D
```
Приёмка: z1.prt `i_point_lines` -> 2 линии (28/26 точек), первая точка (3051.126, 423.432, 528.280);
`srf_prims` -> 15 (splsrf, torus, plane, fillet_srf, cylinder radius=2f0000, ruled_srf height=18e000).

**МАТРИЦЫ СБОРКИ (16.12.2026):** `#FeatDefsCmp.trf_arr` запись = `type/key/idx` +
`e0 02 'transf' 00` + `f9 04 03` + числа, затем `e0 00 'plcm_revnum'`. Для identity-компонентов
поток = `0f 18 e5` ×3 (`0f`=1.0, `18`=0.0; `0xE5` — маркер/неизвестен: при любом числовом X матрица
вырождена, det=0 → это НЕ row-major 3×3). Origin `(0,−24,0)/(0,−49.5,0)/(0,−2.994927,0)` в `transf`
НЕ найден — искать в `dat_ptr(comp_data)`. Статус: OPEN.

**cg/inertia (read_core §14) — не тегами:** `e0 02 cg 00 f8 03` → 3 значения (далее `0x41…`, не тег);
`inertia 00 f9 03 03` → 9 (далее `0x9C…`). Формат значений не раскрыт (raw-double?): OPEN.

**RLE-константы (Google-батл + STEP, 16.12.2026):** `0x0F=1.0`; **`0x10=-1.0`**;
`0x18 0xE4` = `0.0, 0.0` (2 нуля) — **подтверждено** осью STEP `(0,−0.0,−1.0)` = `18 e4 10`;
`0x18 0xE5`/`0x18 0xE6` — счётчики нулей (3/4) — НЕ подтверждено (identity-кейс `0f 18 e5`×3
даёт вырожденную матрицу при любом счёте).

**ОБЩАЯ 8-БАЙТОВАЯ ФОРМУЛА (закрыто 16.12.2026, Google + проверка на байтах):**
8-байтовые теги — замена старшего байта IEEE-754 double. `positive = 0x19,0x1E,0x23,0x28,0x2D`;
`negative = positive + 0x19` (`0x32,0x37,0x3C,0x41,0x46`). `top = 0x3C + (pos_tag − 0x19)//5`;
для negative `top |= 0x80`. Значение = `struct('>d', [top] + 7 байт)`.
Приёмка: `0x2D …` → **6998.9078515768269** = J-Link VOLUME; `0x46` → −6998.9;
`0x19 aa79…` → **+1.83697e-16**, `0x32` → −1.83697e-16 (= cos(3π/2), нулевой остаток поворота на 270°);
`0x1E` → 9.09e-15. `outline6` и `mass_value` после внедрения — без изменений (проверено).

**`local_sys` = 3×4 СК ПОВЕРХНОСТИ внутри детали** (9 ориентации + 3 origin). Torus @0x33df8
(`g4751.prt`): origin ≈ (−2.559, **−49.5**, 0) — координаты живут ЗДЕСЬ; в `.asm` — только `geom_id`.

**КОНСОЛИДИРОВАНО (Google R11, 16.12.2026):**
1. `local_sys` = 3×4 `[R|T]` в СК детали (тор: T=(0,−49.5,0)).
2. `transf` (`#FeatDefsCmp→trf_arr`, `f9 04 03`): в `.asm` **не** END-placement, а базовая ориентация;
   `0f 18 e5`×3 — сжатая единичная запись (E5-счётчик нулей; примечание: как row-major 3×4 даёт
   вырожденную матрицу — противоречие, требует known-plaintext СК).
3. `place_instruction_ptrs` (`f8 07`): `type, offset(0x18=0.0), dim_id/ref_id, geometry1_id(0x81F2),
   geometry2_id, memb_num1/2, memb_id_tab1, attr, sel_assem_pnt/sel_comp_pnt(f8 03)`.
   **Алгоритм без ядра:** `geometry1_id` → компонент `memb_num1` → `local_sys`+параметры поверхности
   в `VisibGeom` его `.prt` → применить `offset` и ориентацию `transf`.
4. **ЗАКРЫТО 16.12.2026:** `geometry1_id` — **varint**; `0x81F2` найден 6 раз в `VisibGeom` g4751
   (0x1ab4,0x1b28,0x3da3,0x409d,0x4278,0x42ac) → связь mate↔поверхность = поиск varint-id в VisibGeom.
   `SolidPrimdata` — **display-cache** (старый 1911: `f2 46…`, новый 2128: `77 86…`; НЕ zlib/raw) —
   вне области парсера; B-rep/точки/СК берутся из `VisibGeom/NovisGeom/BasicData/BasFullData`.
5. **ПОДТВЕРЖДЕНО 16.12.2026 (solver-зацепка):** origin `local_sys` поверхности детали =
   placement компонента в сборке: `local_sys` @0x33dcc даёт `(0, −49.5, 0)` = STEP-origin `(0,−49.5,0)`.
   Т.е. при R=identity `t = P_asm − R·P_part` сводится к origin поверхности; для поворотов — `R` из `transf`.
6. **OPEN (финал):** (а) коды `type` mates (`0x8F`=?) и общий solver при поворотах; (б) микро-константы
   1911 (`0x04/0x01..0x0E`); (в) `i_points` count НЕ нужен (header = `f9 <owner_id varint> <cols>`);
   (г) `info_values`: блоков `f8 1b` много (`g4751`=**31**: M10…M100; `g7805`=**41**; `g7808`=42) —
   привязка блок↔имя инстанса по порядку **вероятна**, но не доказана; (д) архив `PART 797`:
   числа читаются как **`>f` (float32 BE)** и **`<d` (double LE)** — подтверждено (`n1010a`: 36.92, 384.37, 1162.39).
**Ассембли:** готовых матриц в `.asm` нет (`MdlStatus`/`NeuAsmSld` тоже); placement решается по
constraints (`place_instruction_ptrs`: `type=0x8F`, `geometry1_id`, `memb_num1/2`, `sel_assem_pnt/sel_comp_pnt`),
`offset=0`. `−24.0` в `.asm` — таблица ±значений, не placement.

## 0з. РЕГЕНЕРАЦИЯ И ИСПОЛНЕНИЯ (16.12.2026)

- **Флаг регенерации (ЗАКРЫТО 16.12.2026, эталон владельца):** `reg_status\0` + 1 байт:
  **`0x00` = CLEAN** (регенерирована); **ненулевой (`0x66`) = требует регенерации**.
  Доказано diff'ом `213f203900-01-otlivka.prt.28` (до, byte=**0x66**) → `.29` (регенерирована, byte=**0x00**),
  формат `PART 2784 2280 804`. В 1911 (`g4751 @0x4a635`) — 0x00 (clean). В `00080-04.prt` (`PART 2128`)
  ключа `reg_status` нет — проверять наличие ключа, иначе иной маркер.
  Рядом в 1911: `last_regen_feat_id`, `incr_time_stamp`, `topol_state` (regen-блок @0x19e21).
  **Проверено на 120 файлах библиотеки:** `reg_status` = `00` — 69 (clean), `66` — 3 (dirty, напр. `v2-0-0.prt`),
  `none` — 48 (все — архив `PART 797`). Версии: 1911 — 72, 797 — 48.
- **Исполнения:** `Sld_FamilyInfo` → `drv_tbl_ptr, prt_type, name, simpl_rep, inherit_rep,
  p_foreign_source, ext, long_name, model_type`; имя исполнения — `G4751_M8`.
  **`info_values` = 27 mass-свойств экземпляра** (НЕ таблица параметров): после ключа `f8 1b` (count=27),
  затем `fb e2` и ячейки `e2 32`+число. Приёмка g4751: **VOLUME 6998.9079, AREA 3251.4625,
  IXX 11.3856, IZZ 15.09** — совпадают с `mass_value()`. Значит каждое исполнение несёт свой mass-паспорт.
- `Sld_MdlStatus` → `mdl_status_ptr, orig_name, mod_track_data, rec_arr, mtrack_record_ptr`
  (`action_type`, `u_item type/aux_type/id`) — история изменений.
- **Батч 100 деталей (16.12.2026, `D:\PTC\Библиотека 5v3\libraries`):** TOC **72/100**, outline 72,
  mass 70, `reg_status` 72, `srf_prims` 72, `i_point_lines` 1. **28/100 — архивный `PART 797 ...`**
  без `#UGC_TOC` (нет и `#- CMNM`/`#P_object`; есть `@revnum`) — старый mold-library формат,
  нужен отдельный парсер. Отчёт: `D:\AI\PROBA\battle16\batch100.txt`.

## 1. Описание метода (The "How")
Метод основан на прямом бинарном анализе файлов `.prt`, `.asm`, `.drw` с использованием регулярных выражений (`re`) и работы со структурами (`struct`). Это обеспечивает максимальную скорость и автономность.

### Ключевые механизмы:
*   **TOC-Parsing:** Поиск маркера `#UGC_TOC` и навигация по цепочке `NEXT_TOC_ENTRY`. Это позволяет быстро находить смещения (offsets) важных секций (например, `NeuPrtSld`).
*   **Binary Tagging:** Поиск параметров через специфические байтовые маркеры (`\xe2\x33`, `\x27\x88\x20\xe3\x33`).
*   **History Reconstruction:** Извлечение истории изменений через поиск бинарных штампов (stamps) в хвосте файла (`TAIL`).
*   **Role Detection:** Определение роли изделия (сборка, деталь, наследник) через анализ внутренних маркеров (например, `MERGE_BASE_PART`).

## 2. Выявленные «Грабли» (КРАШ-точки)
*   **DATABASE_MISMATCH:** Ошибка `sqlite3.OperationalError: no such table: arch_dims` при попытке слияния (merge) данных. Схема БД в `arch_merge.py` не содержит таблиц для хранения размерных данных.
*   **REDUNDANCY:** Попытки использования `Creoson` (тяжелый интерфейс) вместо легкого `creo_read.py`. Это создает лишние зависимости и точки отказа.
*   **DATA_TRUNCATION:** Ограничение в 20 итераций при парсинге оглавления (`parse_toc`) может привести к потере данных в очень больших или сложных файлах.

## 3. Дорожная карта (Roadmap)
1.  [ ] **Fix Schema:** Добавить создание таблиц `arch_dims` и `arch_dim_ch` в `arch_merge.py`.
2.  [ ] **Enhance Parser:** Реализовать полноценный метод `get_dimensions()` в `creo_read.py`.
3.  [ ] **Optimize TOC:** Пересмотреть лимит итераций в `parse_toc` или оптимизировать поиск.
4.  [ ] **Unified Interface:** Полностью вытеснить Creoson из пайплайна.

**Последнее обновление:** 06.10.2026 (Анализ прорыве и граблей завершен).
