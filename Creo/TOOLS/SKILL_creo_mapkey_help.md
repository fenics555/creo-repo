---
name: creo_mapkey_help
system: Creo
description: Use when: макросы (mapkey) Creo 13 по русской справке — Mapkeys.pro, запись, сочетание клавиш ($F3), паузы и Resume Prompt, вкладка OS Script, вложенные макросы (%<имя>, до 5 уровней), ссылки в menu_def.pro, инкрементальный макрос, native_kbd_macros. Ссылается на закон, закон не пересказывает.
when: mapkey, макрос, Mapkeys.pro, record mapkey, $F3, пауза для ввода, OS Script, вложенный макрос, %, menu_def.pro, relation_text_trail_output, native_kbd_macros, load_mapkeys_run_dir
priority: high
date: 15.12.2026
executor: Kilo
---

# MAPKEY (МАКРОСЫ) — СПРАВОЧНИК ПО СПРАВКЕ CREO13

Счётчик с диска (свежий): имён `mapkey` в русской справке — 14 html (12 в `fundamentals\fundamentals\`, 1 `simulate\`, 1 `whats_new_pma\`); в отчёте Этапа 1 (стр. 69) — 16. Факт = свежая цитата (`.clinerules` §3.2). Опции config.pro — `SKILL_creo_config_pro_help.md`.

## Файл Mapkeys.pro (`About_Mapkeys.html`)
«Начиная с версии Creo Parametric 11.0.0.0, макросы сохраняются в файле Mapkeys.pro» (сочетание клавиш, метка, содержимое, описание). Загрузка по умолчанию — `<User>\AppData\Roaming\PTC\ProENGINEER\Wildfire\.wf\.Settings`; из run_dir — только при `load_mapkeys_run_dir = Yes` (тогда профиль не читается и не пишется); совместимо с `load_ui_customization_run_dir` (Mapkeys.pro + creo_parametric_customization.ui из одной папки). Макросы администратора неизменяемы; пользовательские — свои группы в диалоге; наследованные mapkey из config.pro/config.sup надо удалить и перенести в Mapkeys.pro (иначе предупреждения).

## Запись (`To_Define_a_Mapkey.html`)
Файл > Опции > Настройки макросов > New. Поле «Сочетание клавиш»: функциональная клавиша — с `$` (например `$F3`). Варианты обработки запросов: Record keyboard input (по умолчанию) / Accept system defaults / Pause for keyboard input. Пауза записывается в любом месте макроса с пользовательской подсказкой — диалог «Возобновить запрос» (Resume Prompt): при выполнении макрос останавливается, печатает подсказку, ждёт Resume/Cancel. Вкладка OS Script — выполнение команд ОС без сворачивания окна (пример справки: копирование config-файла из общего каталога в рабочую папку).

## Три правила выполнения (`Mapkey_Execution.html`)
1. Если первая команда макроса не видна на экране, система проверяет последующие по очереди и стартует с первой доступной — поэтому последовательности строят от меню верхнего уровня; макрос не работает, если команда недоступна.
2. Команда, запрашивающая клавиатурный ввод, приостанавливает макрос до ввода.
3. Выбор мышью приостанавливает выполнение (можно строить объектно-независимые макросы); многовариантный выбор на паузе может привести к сбою.
Именование: при сокращении клавиатурных команд (опция `=on`) последовательность не должна начинаться с букв имён команд (`cc` перехватится как ChangeWindow) — начинать с `/`, скобки, `!`. Локальные языки: `native_kbd_macros = no` — макросы на английском не переписываются.

## Вложенные макросы (`Example__Creating_Nested_Mapkeys.html`)
Пример справки:
`mapkey $F1 #VIEW;#PREVIOUS;`
`mapkey $F2 %$F1;#VIEW;#REPAINT;`
Глубина вложения — не более 5 уровней. В `menu_def.pro` ссылка на макрос — `%<mapkey name>` (пример: `@setbutton PART Update#Model %repaint`).
🚩 НЕТ ДАННЫХ: спецсимволы паузы `%u`/`%s` в русской справке CREO13 не подтверждены — Select-String по всем mapkey-страницам даёт 0 совпадений; справка описывает паузы через выполнение (правила выше) и вкладку OS Script, а вложенность — через `%<имя>`.

## Инкрементальный макрос (`About_an_Incremental_Mapkey.html`)
Запись: `relation_text_trail_output = yes` + `relation_tool_mapkey_behavior = increment`, только в диалоге Уравнений; записывает точку вставки и добавленный текст; выполняет с записанной точки; не удаляет существующий текст, если не определено заранее.

## Диалог Mapkeys (`Mapkeys_Dialog_Box.html`)
New / Modify / Run / Delete / Save Changed / Save Selected / Import / Export Selected / Export All. Размещение на ленте/QAT — Категория «Макросы» в Настройке (to_add_a_mapkey, to_add_mapkeys_to_ribbon_and_qat, To_Add_a_Mapkey_to_the_Menu_Bar_or_Toolbars).

=== END ===
