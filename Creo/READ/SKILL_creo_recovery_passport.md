---
name: creo_recovery_passport
system: Creo
description: "Use when: SKILL-СПРАВОЧНИК: ПАСПОРТ ВОССТАНОВЛЕНИЯ ДЕКОДЕРА CREO ( creo read.py )"
when: SKILL-СПРАВОЧНИК, ПАСПОРТ, ВОССТАНОВЛЕНИЯ, ДЕКОДЕРА, CREO, read.py
date: 24.12.2026
---

# SKILL-СПРАВОЧНИК: ПАСПОРТ ВОССТАНОВЛЕНИЯ ДЕКОДЕРА CREO (`creo_read.py`)

> Справочник (не процедура). Нужен, если библиотека `D:\AI\tools\plm_reader\creo_read.py` пропала.
> Создан 15.12.2026 по слову владельца. Связан: `SKILL_creo_raw_reader.md` §0е, `SKILL_creo_read_core.md`, `SKILL_creo_toc_map.md`.

Один файл-библиотека (~494 строки, 34 функции). Восстанавливать в порядке: **TOC → числа → структуры → паспорт**.

## 1. Числа — `read_creo_num(buf, pos) -> (nbytes, value|None)`

```
0x28, 0x9B            -> 0.0 (1 байт)
0x0F -> 1.0 (1)  0x18 -> 0.0 (1)
0xED + 8 байт BE      -> IEEE-754 double (9); брать, если |v| < 1e12
0x2F(+) / 0x48(-) +2  -> 3 байта: E=(b1>>4)&0x0F; F=((b1&0x0F)<<8)|b2;
                         val = 2^(E+1) * (1 + F/4096)
0x2D(+) / 0x46(-) +7  -> 8 байт: top = 0x3C + (pos_tag-0x19)//5; negative = pos+0x19 (+0x80);
                         val = struct('>d', [top] + 7 байт). Группа: pos {0x19,0x1E,0x23,0x28,0x2D},
                         neg {0x32,0x37,0x3C,0x41,0x46}. Приёмка: 0x2D volume=6998.9078515768269;
                         0x19 aa79.. = +1.83697e-16, 0x32 = -1.83697e-16.
7-байт (mass_prop)    -> e3 32 [tag][6 байт] f7 14; при tag==0xF7 пропуск 2 байт (f7 20);
                         top = 0x3E + (tag-0x23)//5; val = struct('>d', [top][body6][00])
```

Доказательства: `PRO_MP_TRF_11..TRF_43` (identity: диагональ 0f, вне 18); `mass/(density·volume)=1.000000000`; J-Link массы — §0д raw_reader.

## 2. TOC — `parse_toc(raw) -> {name: (offset, length)}`

Два регекспа, оба после каждого `#UGC_TOC`, окно 16 КБ:

```
main: (?:^|[\r\n\x00])([A-Za-z0-9_:#.-]{2,64})\s+([0-9a-fA-F]{2,8})\s+([0-9a-fA-F]{1,8})\s+([0-9a-fA-F]{1,8})\s+(\d{3,5})\s+(-?\d+)\s+(-?\d+)\s+([0-9a-fA-F]{4})\s+([0-9a-fA-F]{4})
alt:  (?:^|[\r\n\x00])([A-Za-z0-9_:#.-]{2,64})\s+([0-9a-fA-F]{2,8})\s+([0-9a-fA-F]{1,8})(?=[ \r\n#])
```

Валидация: `off+len <= size`; `len>0`; `name != NEXT_TOC_ENTRY`; первое вхождение выигрывает.
Alt нужен для строк с доп. полями (`SolidPrimdata 3909 1ac 2a0 1911 a 1 afb7 f9eb`).

## 3. Функции (сигнатуры)

- Ядро: `read(path)->bytes`, `parse_toc(raw)`, `real(raw,key)`, `read_creo_num(buf,pos)`
- Структуры: `outline6(raw)->(min,max)`, `section_fields(raw,anchor,limit=40,span=4096)->[e0-ключи]`,
  `simp_rep_props(raw)->[PRO_MP_*]`, `mass_value(raw,key)->float`, `record_numbers(raw,pos,count)->(vals,end)`,
  `outline_bbox_mm(raw)`
- Паспорт/параметры: `params(raw,toc=None)`, `param(raw,names_list,default="")`, `params_legacy(raw)`, `compose(raw,rule)`, `passport(path,stems=())`
- Текст/служебное: `smart_decode`, `smart_decode_strip`, `clean_creo_font`, `stem`, `canon_model`,
  `role(raw,stems,me)`, `user_time`, `last_hist`, `names`, `get_structural_data`
- Превью: `cut_preview(raw,want)`, `_find_jpg`, `_find_bmp`, `jpeg_size`
- Заглушки: `extract_family_info`, `extract_drw_fields`, `extract_mfg_fields`

## 4. Самопроверка (обязательна после восстановления)

```
python -m py_compile creo_read.py
python -X utf8 D:\AI\tools\agent_settings\tmp\run_2026-11-23\selftest_creo.py
   -> ETALON match: {rev:True, author:True, revdate:True, material:True, size:True}
mass_value: g4751 M=0.054731459399330790 V=6998.9078515768270 A=3251.4624954570140
            g8922 M=0.089199957833190960 V=11350.039169511509 A=4322.1744870997060
            asm   M=0.14393141723252170 V=18348.947021088334 A=7573.6369825567200
outline6:   g4751 (-18.54,-24,-10)..(18.53,30.99,10); g8922 (0,-13.5,-13.5)..(0,13.5,13.5)
```

## 5. Чего в скиллах НЕТ

Байт-в-байт код `params/passport/role` (только назначение) и тестовые фикстуры.
Решение: хранить снапшот кода в `D:\AI\repo\Creo\TOOLS\` (по слову владельца).
