---
name: creo_modelcheck_common_files
system: Creo
description: Use when: ModelCHECK — справочник по встроенной базе Common Files: каталоги проверок (12 групп), описания проверок html, отчётные шаблоны, таблицы посадок ISO (tol_tables .ttl). Только чтение D:\PTC (READ-ONLY).
when: modelcheck, modchk, STD_DTL_SETUP, проверки модели, tol_tables, посадки, iso, ttl, каталог проверок, msg_mc
priority: high
date: 15.12.2026
executor: Kilo
---

# ModelCHECK и таблицы допусков — база `Common Files` Creo 13.4.1.0 (READ-ONLY)

Источник: `D:\PTC\CREO13\Creo 13.4.1.0\Common Files\modchk\` (354 файла) и `...\tol_tables\iso\` (58 файлов). Факты — счётчики/чтение 15.12.2026, сверка в `D:\AI\tmp\log\reports\REPORT_creo_common_files_2026-12-15.md`.

## 1. Дерево `modchk`

| Папка | Что |
|---|---|
| `templates\` | отчётные шаблоны ModelCHECK: `mctempl.html` (экранный), `mcprntempl.html` (печатный), `mcdtltempl.xsl` (DTL-файл для ModelCHECK), `mc.css`, `mchead.js`, `mctopban.js`, `mctabarea.js`, `mcdetfunc1–4.js` (детали проверок), `mcprnhead.js`, `mcprntabarea.js`, `mcprntopban.js`, `tooltip.js` |
| `templates_new\` | новая версия: `mcexptmpl.xml` (XML-экспорт отчёта), `rchead.js`, `rctabarea.js` (режим REVIEW), остальное как `templates\` |
| `text\russian\config\text\` | 12 каталогов текстов проверок на русском: angles, custom_checks, designers, external_access, holes, lists, msg_mc, notes, rel_update, req_note, thick, unacc_note (+ `aaa.dtl`, `bbb.dtl`, `detail_info.dtl`) |
| `text\usascii\config\text\` | те же 12 на английском |
| `text\...\info\checks\` | описания проверок HTML: usascii — 159 страниц, russian — 2 (`Description.html`, `RuleCHECK.html`). Подтверждён `std_dtl_setup.html` (план Этапа 5) и `std_symbols.html`, `layer_item_std.html`, `ft_std_parms.html`. `STD_DRW_DTL_FILE` как файл НЕ найден — НЕТ ДАННЫХ по нему |
| `images\` | 60 картинок описаний |

## 2. Что дают каталоги проверок (по файлам)

- `msg_mc.txt` — тексты сообщений ModelCHECK (что печатается в отчёте);
- `designers.txt` — проверка автора/владельца; `angles.txt` — углы (линии/грани); `holes.txt` — диаметры отверстий; `thick.txt` — толщины; `notes.txt` / `req_note.txt` / `unacc_note.txt` — примечания (требуемые/недопустимые); `lists.txt` — списки; `rel_update.txt` — обновлённые связи; `custom_checks.txt` — пользовательские проверки; `external_access.txt` — доступ извне (внешние ссылки).
- `detail_info.dtl` — DTL-настройки, читаемые ModelCHECK при проверке чертежей; `aaa.dtl`/`bbb.dtl` — примеры DTL.

## 3. `tol_tables` — 58 таблиц посадок ISO (`tol_tables\iso\`)

- Формат `.ttl` — **бинарный** (текстовый поиск запрещён — `crash\SKILL_crash_creo-text-not-binary.md`); используется ModelCHECK/размерами как таблицы допусков посадок.
- Состав: 30 файлов `hole_*.ttl` (a…zc) + 28 `shaft_*.ttl` (a…zc) — стандартные поля допусков ISO (буква поля = имя файла); `general_def.ttl`, `broken_edge.ttl`.
- Имена букв A–Zc соответствуют стандартным полям (h…z, za/zb/zc — расширенные) — полный словарь имён в отчёте Этапа 5.
- Связь: таблицы посадок читаются размерами/ModelCHECK через config.pro (полная картина опций — `TOOLS\SKILL_creo_config_pro_help.md`); тема DTL-файлов ModelCHECK — `detail_info.dtl` выше и `DOCS\SKILL_creo_dtl_options_help.md`.

## 4. Как пользоваться

1. Для текстов отчёта ModelCHECK на русском — читать `modchk\text\russian\config\text\*.txt` (plain text, читать можно).
2. Для описания конкретной проверки — `modchk\text\usascii\info\checks\<проверка>.html` (russian почти пуст — только 2 страницы).
3. Для шаблонов отчётов — `templates_new\` (XML-экспорт `mcexptmpl.xml`).
4. Посадки — только по именам `tol_tables\iso\*.ttl`; содержимое — через Creo (бинарь), не текстом.

=== END ===
