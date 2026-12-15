---
name: creo_config_pro_help
system: Creo
description: Use when: config.pro по русской справке CREO13 — типы файлов (config.pro/.ui/config.sup/config.win), порядок загрузки, редактор опций, правила сохранения, производительность (fasthlr, lods, frames_per_sec), регенерация, экспорт STEP/PDF, среда, опции TOOLKIT. Ссылается на закон, закон не пересказывает.
when: config.pro, config.sup, config.win, .ui, редактор конфигурации, fasthlr, lods_enabled, frames_per_sec, step_export_dwg_views, u3d_create_color_surfaces, экспорт PDF, dop профиль, load_mapkeys_run_dir, search_path_file, template_drawing
priority: high
date: 15.12.2026
executor: Kilo
---

# CONFIG.PRO — СПРАВОЧНИК ПО СПРАВКЕ CREO13

Счётчики с диска (свежие, 15.12.2026): папка `russian\configuration_options\` — 59 файлов (html+png); имён с `config` по русской справке (глубина ≤2) — 493; в отчёте Этапа 1 (стр. 69) — «config 519», расхождение из-за другого контура счётчика. Факт = свежая цитата (`.clinerules` §3.2). Опции чертежа `.dtl` — `..\DOCS\SKILL_creo_dtl_options_help.md`, mapkey — `SKILL_creo_mapkey_help.md`, TOOLKIT-слой — `..\API\SKILL_creo_api_overview_help.md`.

## Типы файлов и порядок загрузки (`About_Configuration_Files.html`)
- `config.pro` — текстовый файл настроек; каждая строка — опция; формат: `config_option_namevalue` (пример справки: `prompt_on_exityes`).
- `.ui` — файл пользовательской настройки (лента, окна); `config.win` — настройки окон; `config.sup` — «защищённый системный файл конфигурации… значения невозможно переопределить более локальными config.pro»; заблокированная опция получает значок блокировки.
- Порядок чтения при запуске: сначала `config.sup`, затем `config.pro`, `config.win`, `menu_def.pro` по путям: 1) `<creo_loadpoint>\<version>\Common Files\text`, 2) регистрационный каталог (домашняя папка), 3) переменная среды `PTC_CREO_ALT_SETTINGS_PATH`. При дублировании опции применяется последняя прочитанная.
- `config.win` по умолчанию загружается при запуске, если не найдены другие; нестандартный — Файлы > Настройка экрана > Файл > Открыть настройки.

## Редактор опций (`Using_the_Options_Dialog_Box.html`, `To_Set_Pro_ENGINEER_Fundamentals_Config_O.html`)
Файл > Опции > Редактор конфигурации. Источники: Admin/Common Files\text, Home, Login, Startup/Run, импортированные; Show: Only changed / Current Session / All Options; «Показать источник опции» — столбец Source. Значок статуса: немедленно / следующий объект / следующая сессия / недопустимая опция. Поиск опций по ключевому слову, сортировка по категориям. При Apply изменения идут в текущий файл; при «Current Session» — в `current_session.pro` рабочей папки. Правила сохранения по папкам: Admin сохраняет все загруженные; Home — из home/startup+импортированные (admin не сохраняются); Startup — только startup+импортированные. Импорт/экспорт — файл `.pro` (по текущему фильтру).

## Производительность и память (`to_improve_dynamic_display_quality.html`, `About_Environment_Settings.html`)
- `fasthlr` — аппаратное ускорение удаления скрытых линий при динамическом вращении.
- `frames_per_sec` / `frames_per_sec_value` — гарантированная частота кадров при вращении.
- `lods_enabled` / `lods_value` (0–100%, по умолчанию 100%) — уровни детализации затенённой модели.
- Среда: «Сохранить изображение с моделью» (быстрее открывает объекты — графика не пересчитывается); ускорители экземпляров family table: saved objects / none / explicit / always; распределённые вычисления — выбор хостов.

## Регенерация (`To_Customize_Regeneration.html`, `stopping_regeneration.html`)
Диспетчер регенерации (Regenerate > Regeneration Manager): список требующих компонентов; Настройки: «Создать резервные копии моделей», обработка массовых свойств (Automatic Update / Report Outdateness / By Request / Check Upon Save). При остановке: нерегенерированные модели исключаются из списка, начавшие — завершают; верхний уровень всё равно сообщает о необходимости регенерации.

## Экспорт STEP/PDF (`data_exchange\interface\`)
- PDF: модели — U3D-графика или растровое 2D; `u3d_create_color_surfaces = yes` — цвета граней в 3D PDF; чертежи — PDF и PDF/A-1 (шрифты встраиваются, без сжатия); профили экспорта — XML-файлы `.dop`.
- STEP: `step_export_dwg_views` — no (по умолчанию, только 2D) / as_3d_views / as_3d_views_assoc_draft; протоколы: ap202_is, ap203_is (по умолчанию в 3D), ap203_is_ext, ap203_e2 (PMI, материал, параметры), ap209_dis, ap214_is (слои, штриховка, символы Unicode), ap242_e3 (PMI семантика, опорные элементы).
- Экспорт — Файл > Сохранить как > Сохранить копию или Экспорт; результат публикации на вкладке Настройка экспорта.

## Шаблоны и библиотеки (basic_settings, стр. 61–72 — свежая цитата Этапа 3)
`drawing_setup_file`/`format_setup_file` (prodetail.dtl/iso.dtl), `template_drawing` (c_drawing.drw/a3_drawing.drw), `template_solidpart`, `template_boardpart`, `search_path_file` (`$CREO_COMMON_FILES\ifx\parts\prolibrary\search.pro`), `tolerance_standard` (ansi/iso), `todays_date_note_format`; папка символов — `pro_symbol_dir` (`..\STANDARDS\SKILL_creo_drawing_symbols_gtol_help.md`).

=== END ===
