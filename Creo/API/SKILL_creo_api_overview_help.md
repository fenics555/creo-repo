---
name: creo_api_overview_help
system: Creo
description: Use when: архитектурный обзор API Creo 13 по справке и Common Files — Object TOOLKIT C++/Java, J-Link, Creo.JS, Web.Link, VB API, регистрация приложений (creotkdat/protkdat/prodevdat/toolkit_registry_file), add_java_class_path, где лежат руководства PDF. Ссылается на закон, закон не пересказывает.
when: API обзор, OTK, Object TOOLKIT, J-Link, creojs, weblink, vbapi, protoolkit, creotkdat, protkdat, toolkit_registry_file, add_java_class_path, otkug, creojsug
priority: high
date: 15.12.2026
executor: Kilo
---

# API CREO 13 — АРХИТЕКТУРНЫЙ ОБЗОР ПО СПРАВКЕ И Common Files

Дом канала — `..\SKILL_creo_api_ecosystem.md` (один объектный слой `pfc*` у Creo.JS/OTK C++/Java/VB/Web.Link/J-Link; CREOSON — JSON-сервер поверх J-Link) и `SKILL_creo_creojs_api.md`; здесь — только свежие данные CREO13. `.clinerules` §3.2.

## Регистрация приложений TOOLKIT (`configuration_options\creo_parametric_toolkit_configuration_options.html`)
Для конфигурирования приложения Creo TOOLKIT нужна одна из опций config.pro: `creotkdat`, `protkdat`, `prodevdat`, `toolkit_registry_file` — путь к текстовому файлу реестра Toolkit, который Creo читает при запуске. Другие опции модуля (свежая цитата):
- `add_java_class_path` — добавляет значение в переменную среды Java CLASSPATH «используемую для поиска классов в программах J-Link»; несколько путей — через `;` в Windows.
- `allow_gmb_tkapi` (no* / yes) — разрешить многотельным моделям интерфейсы API, «устаревшие из-за многотельности».
- `enable_protk_xml_schema` (no* / yes) — проверка XML-схемы XML-файлов констр. элементов Pro/Toolkit.

## Раскладка Common Files (счётчик с диска, 15.12.2026)
В `D:\PTC\CREO13\Creo 13.4.1.0\Common Files\` — 39 подпапок; API-каналы: `otk` (код/примеры), `otk_cpp_doc`, `otk_java_doc`, `otk_java_free`, `creojs`, `weblink`, `vbapi`, `protoolkit`, `ifx` (интерфейсные части), `afx`. PDF-руководства — 27 по дереву (счётчик глубина ≤3; в плане Этапа 4 стояло «45» — расхождение, приводится по счётчику): `otk_cpp_doc\otkug.pdf`, `otk_cpp_doc\OTK_Cxx_GSG.pdf`, `otk_cpp_doc\Otk_Cxx_RelNotes.pdf`, `otk_java_doc\otk_javaug.pdf` (+GSG/RelNotes), `creojs\creojsug.pdf` (+RelNotes), `weblink` (2), `vbapi` (2), `protoolkit` (4), `help` (14). PDF — только по списку имён (не «в лоб»).

## Отличия каналов (по справке и дому)
- OTK C++/Java и J-Link — компилируемые приложения, регистрируются файлом реестра (см. опции выше); Java-канал опирается на CLASSPATH (`add_java_class_path`).
- Creo.JS — встроенный JS-биндинг `pfc*`, руководства `creojs\creojsug.pdf`.
- Web.Link — веб-клиент поверх pfc; VB API — COM-обёртка pfc для Visual Basic.
- CREOSON — JSON-сервер поверх J-Link (дом: `..\CREOSON\`).
Текстовый поиск по бинарникам Creo запрещён (`crash\SKILL_crash_creo-text-not-binary.md`).

## Ключевые страницы источника
`configuration_options\creo_parametric_toolkit_configuration_options.html`, `configuration_options\About_Configuration_Files.html` (menu_def.pro), `whats_new_pma\ux_mapkey_enhancement.html` (UI-мелочи), PDF-руководства по списку выше. Связь с Этапом 5 (инвентарь Common Files) — `..\..\..\ЭСТАФЕТЫ\PLAN_CREO_HELP_KNOWLEDGE.md`.

=== END ===
