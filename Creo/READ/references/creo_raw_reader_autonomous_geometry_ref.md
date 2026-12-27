# SKILL_creo_raw_reader (reference)

> Нарезка F-3 (проход 10, 27.12.2026): main [SKILL_creo_raw_reader.md](../SKILL_creo_raw_reader.md) — оглавление и якоря; сюда перенесено дословно (фактически: §0ж).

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
