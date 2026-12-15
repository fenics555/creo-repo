---
name: creo_dtl_options_help
system: Creo
description: Use when: файлы настроек чертежных объектов (.dtl) по справке CREO13: что загружается по умолчанию (drawing_setup_file, format_setup_file, prodetail.dtl / iso.dtl), проверка ModelCHECK STD_DTL_SETUP, STD_DRW_DTL_FILE, ЕСКД-опции чертежа; различие «документация» и «файлы настроек предприятия». Ссылается на закон, закон не пересказывает.
when: detail.dtl, prodetail.dtl, iso.dtl, drawing_setup_file, format_setup_file, STD_DTL_SETUP, STD_DRW_DTL_FILE, настройки чертежа по умолчанию, dtl
priority: medium
date: 15.12.2026
executor: Kilo
---

# detail.dtl / ФАЙЛЫ НАСТРОЕК ЧЕРТЕЖНЫХ ОБЪЕКТОВ — справочник по справке CREO13

## Что установил счётчик (факт)
Файла с именем `detail.dtl` в русской справке нет — 0 совпадений по имени (`REPORT_creo_help_inventory_2026-12-15.md` стр. 78); упоминания только в тексте тем. Фактические `.dtl` предприятия лежат вне справки (CREO-LOCAL-SETUP/настройки) — не путать «документацию» и «настройки предприятия» (флаг плана Этапа 3).

## Файлы настроек по умолчанию (`configuration_options/basic_settings.html`, свежая цитата стр. 61/72)
- `drawing_setup_file` → `$PRO_DIRECTORY\text\prodetail.dtl` (английская система) / `$PRO_DIRECTORY\text\iso.dtl` (метрическая);
- `format_setup_file` → те же `prodetail.dtl` / `iso.dtl`;
- реестр опций: `prodetail.dtl` — `configuration_options_sx.js` стр. 2567, `configuration_options\pairs\pair46.js` стр. 40 (`{"prodetail.dtl":1,"iso.dtl":1}`).
`.dtl` — файл настроек чертежных объектов (таблицы, ячейки, оформление); содержимое config.pro по умолчанию зависит от выбранной при установке системы единиц.

## Проверка ModelCHECK (`model_analysis/modelcheck/std_dtl_setup.html`)
`STD_DTL_SETUP` (Y/N/E/W): «Производится сравнение текущих настроек чертежных объектов со стандартным файлом чертежных объектов на диске. Если обнаруживаются какие-либо отличия, Creo ModelCHECK может установить настройки чертежных объектов равными значениям, перечисленным в стандартном файле». Для разных форматов — разные стандартные `.dtl` через опцию `STD_DRW_DTL_FILE`. Предлагаемые настройки: Inter `E`, Batch `E`, Regen `W`, Save `W`.

## ЕСКД-опции, живущие в настройках чертежа
`cutting_line = std_eskd` (GB: `std_gb`), `cutting_line_segment = 0`, `crossec_arrow_width`, `crossec_arrow_style` (`head_online` для ЕСКД), `crossec_text_place` (`above_tail`) — свежая цитата в `..\STANDARDS\SKILL_creo_drawing_symbols_gtol_help.md` (страница `About_Displaying_Cutting_Line_ESKD_GB.html`). База ЕСКД — `SKILL_creo_drawings_eskd.md`, живые значения config.pro — `SKILL_creo_company_config.md`.

## Связка с таблицами
Символы отчёта и шаблоны ячеек repeat-областей (число цифр в количестве, подобласти) задаются в настройках таблицы отчёта — см. `..\STANDARDS\SKILL_creo_drawing_repeat_region_help.md`.

=== END ===
