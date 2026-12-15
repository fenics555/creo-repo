---
name: creo_drawing_repeat_region_help
system: Creo
description: Use when: гибкие области данных (Repeat Region) в таблицах/спецификациях чертежей Creo 13 по русской справке: типы областей, фильтры, уравнения внутри таблиц (&rpt.rel.*, if exists), символы отчёта (rpt.index/rpt.qty/asm.mbr.name), атрибуты области, фиксация индекса, выноски BOM. Ссылается на закон, закон не пересказывает.
when: repeat region, гибкая область данных, TBL REGIONS, FILTER REG, FIX INDEX, REGION ATTR, rpt.index, rpt.qty, asm.mbr.name, rpt.rel, if exists таблица, выноска позиции BOM, спецификация
priority: high
date: 15.12.2026
executor: Kilo
---

# REPEAT REGION (гибкие области данных) — справочник по справке CREO13

Источник: `D:\PTC\CREO13\Creo 13.4.1.0\creo_help_pma\russian\detail\` — по имени `repeat` счётчик 24 файла; 32 по всей справке (`REPORT_creo_help_inventory_2026-12-15.md` стр. 69, 74: detail 21, manufacturing 4). Факт = свежая цитата (`.clinerules` §3.2). ЕСКД-основы — `SKILL_creo_drawings_eskd.md`, опции оформления — `..\DOCS\SKILL_creo_dtl_options_help.md`.

## Суть
Динамические таблицы отчётов построены на «интеллектуальных» ячейках — гибких областях данных: «расширяются или сжимаются для размещения того количества данных, которым обладает в настоящий момент времени связанная с ними модель» (`Understanding_Repeat_Regions.html`). Содержимое задаётся символами отчёта как текст ячейки: `rpt.index`, `asm.mbr.name`, `rpt.qty`. Таблицы одинаково работают в чертежах, схемах и файлах отчётов.

## Символы отчёта — уровни (`To_Enter_Report_Parameters_into_a_Repeat_Region.html`)
- Первый уровень: `asm` (сборка), `dgm` (схема), `fam` (таблица семейства), `harn` (обвязка), `mdl` (модель), `rpt` (отчёт). Второй: `mbr` (участник), `param`, `body`.
- В сборочном чертеже тело попадает в запись области только если обозначено `*.prt`/`*.asm` в диалоге Обозначить (`Model > Model Intent > Designate`); в чертеже детали вспомогательное тело в запись не перечисляется.
- Ввод текста ячейки: ПКМ > Свойства; символ — ПКМ > Символ отчёта; двойной щелчок по ячейке открывает тот же диалог.

## Определение области (`To_Define_Repeat_Regions.html`)
Ячейка > вкладка Таблица > Гибкая область данных (или ПКМ) > меню `TBL REGIONS` > Add: `Simple` (одномерная) или `Two-D` (двумерная: внешняя граница + ячейка для верхней границы подобласти строки/столбца) > Done. Область может занимать две и более строк.

## Фильтры (`To_Add_a_Filter_to_a_Repeat_Region.html`)
`TBL REGIONS` > Filters > выбрать область > `ФИЛЬТР ОБЛАСТИ (FILTER REG)` > Add > выражение с клавиатуры > Done. Существующие области регенерируются по фильтру.

## Уравнения внутри таблиц (`&rpt.rel.*`)
Путь: `TBL REGIONS` > Уравнения (Relations). До уравнения нужно добавить локальный параметр. Канонический пример справки (`If_exists_syntax_in_repeat_region.html`):
`bomname = asm_mbr_name if exists ("asm_mbr_overridename")`
`bomname = asm_mbr_overridename`
`endif`
Используется `rpt.rel.user_defined` — «пользовательский параметр уровня гибкой области данных. Нет необходимости включать этот параметр в детали». После — `Обновить таблицы`.

## Атрибуты области (`REGION ATTR`, `About_Formatting_Repeat_Regions_by_Attribute.html`)
- `Duplicates` — каждое вхождение отдельной строкой; `No Duplicates` — одно строкой (с `&rpt.qty` показывает количество); `No Dup/Level` — по уровням счёта.
- `Recursive` — все уровни данных; `Flat` — только верхний.
- `Min Repeats` — минимум повторений (по умолчанию 1; `0` предотвращает пустые строки).
- `Нач индекс (Start Index)` — нумерация `&rpt.index` продолжается там, где закончилась другая область; вложенным областям атрибут не назначается; `No Start Idx` — начать с 1.
- `Bln By Part` / `Bln By Comp` — перепривязка выносок позиции BOM при подавлении/замене компонента.
- Шаблон ячейки задаёт число цифр в количестве; в двунаправленных областях изменение первого столбца влияет на каждый столбец.

## Индексы и фиксация позиций (`To_Fix_the_Index_of_a_Repeat_Region.html`)
`TBL REGIONS` > `Фикс. индекс (FIX INDEX)`: Fix / Unfix / Record / Index / Region. Индекс нельзя фиксировать, если он уже зафиксирован за другой записью; изменения видны после Done. Последовательная нумерация между областями — через `Start Index` (`About_Sequentially_Indexing_Separate_Repeat_Regi.html`), связь двух областей — «Связь индексов двух гибких областей данных».

## Вложенные области
`TBL REGIONS` > вложенные области (`To_Create_Nested_Repeat_Regions.html`, `Examples__Nested_Repeat_Regions.html`, `Nesting_Repeat_Regions.html`): области не перекрываются; записи внешней области — под «имя элемента», внутренней — под «имя подэлемента»; пустые строки уровня убираются `Min Repeats = 0`.

## Выноски позиции BOM (`About_BOM_Balloons.html`)
Круглые отметки на виде сборки; информация извлекается из гибкой области, настроенной как область выносок; символы `rpt.index` и `asm.mbr.name`. Типы: простая, с количеством (верх — индекс, низ — `rpt.qty`), пользовательская (символ, сохранённый как символ выноски). Компоненты с несколькими телами не поддерживаются.

## Ключевые страницы источника (detail\)
`Understanding_Repeat_Regions`, `To_Define_Repeat_Regions`, `To_Add_a_Filter_to_a_Repeat_Region`, `To_Enter_Report_Parameters_into_a_Repeat_Region`, `To_Fix_the_Index_of_a_Repeat_Region`, `To_Unfix_an_Index...`, `About_Formatting_Repeat_Regions_by_Attribute`, `If_exists_syntax_in_repeat_region`, `Examples__Nested_Repeat_Regions`, `Nesting_Repeat_Regions`, `About_Sequentially_Indexing_Separate_Repeat_Regi`, `About_Sorting_in_a_Repeat_Region`, `About_Excluding_Items...`, `To_Show_Family_Tables_with_Repeat_Regions`, `About_BOM_Balloons`.

=== END ===
