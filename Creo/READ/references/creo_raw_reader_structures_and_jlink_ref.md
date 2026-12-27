# SKILL_creo_raw_reader (reference)

> Нарезка F-3 (проход 10, 27.12.2026): main [SKILL_creo_raw_reader.md](../SKILL_creo_raw_reader.md) — оглавление и якоря; сюда перенесено дословно (фактически: §0в–§0е).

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

Восстановление `creo_read.py` — в отдельном справочнике: **`SKILL_creo_recovery_passport.md`**
(формулы чисел, регекспы TOC, сигнатуры 34 функций, эталоны самопроверки).
