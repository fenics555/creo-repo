---
name: creo_sdk_examples_common_files
system: Creo
description: Use when: нужны встроенные API-доки и примеры кода Creo 13 из Common Files — где лежат otk_cpp_doc/otk_java_doc/protoolkit/creojs/weblink/vbapi, примеры .c/.java/.vb/jscript, русское руководство TOOLKIT. READ-ONLY.
when: otk, protoolkit, creojs, weblink, vbapi, примеры кода, sdk, online_help, пример .c, .java, .vb, jscript, protk.dat, GSG
priority: high
date: 15.12.2026
executor: Kilo
---

# SDK-документация и примеры кода в `Common Files` Creo 13.4.1.0 (READ-ONLY)

Дополнение к `API\SKILL_creo_api_overview_help.md` (Этап 4: регистрация приложений и PDF-руководства — не дублируется). Здесь — **где лежат документация и примеры** и что именно в них найдено (счётчики 15.12.2026, отчёт `D:\AI\tmp\log\reports\REPORT_creo_common_files_2026-12-15.md`).

## 1. HTML-документация по API (полные справочники)

| Путь | Объём | Что |
|---|---|---|
| `...\Common Files\protoolkit\online_help\` | 10025 html | Pro/TOOLKIT (C) API — главный справочник |
| `...\Common Files\otk_cpp_doc\` | 2724 html | OTK C++ документация |
| `...\Common Files\otk_java_doc\` | 2696 html | OTK Java документация |
| `...\Common Files\creojs\online_help\` | 1442 html | Creo.JS (pfc*) документация |
| `...\Common Files\weblink\online_help\` | 1558 html | Web.Link документация |
| `...\Common Files\vbapi\online_help\` | 1529 html | VB API документация |

Заголовки/исходники: `otk\otk_cpp` (342 `.h`) и `otk\otk_java`; `protoolkit\includes` (505 `.h`). PDF-руководства по каналам — в `API\SKILL_creo_api_overview_help.md` и отчёте (45 PDF всего по Common Files).

## 2. Примеры кода (ценное)

- `protoolkit\protk_appls\` — приложения-примеры: pt_ac, pt_af_examples, pt_async, pt_autoaxis, pt_basic, pt_geardesign, pt_install_cxx, pt_install_test; 408 файлов `.c` (напр. `creotk_annotations.c`, `PTAEToChamfer.c`, `PTAFExNotesToPlane.c`).
- `protoolkit\otk_appls\mcp_applet` — пример MCP-апплета.
- `otk_java_free\` — `exercises\` (StartExercise5/6…) + `otk_java_appls` (Application.java, Labeler.java, Tracker.java) + README.txt; 134 `.java`.
- `vbapi\` — 31 пример `.vb`: pfcAssembliesExamples.vb, pfcCommandExamples.vb, pfcDrawingExamples.vb, **pfcModelCheckExamples.vb**, pfcRelationsExamples.vb и т.д. (полный список — в отчёте Этапа 5).
- `weblink\weblinkexamples\` — `html\` и `jscript\` (примеры встроенного Web.Link в браузере).
- `protoolkit\scripts\` — служебные карты API: `protk2otkmap.txt`, `protkmap.txt`, `mark_deprecated.pl`, `mcm_map.txt`.
- `protoolkit\protk.dat` — живой пример файла регистрации (NAME/EXEC_FILE/TEXT_DIR/STARTUP/REVISION) — для формата смотри `API\SKILL_creo_api_overview_help.md`.

## 3. Русское руководство

- `protoolkit\russian\Creo_Toolkit_GSG.pdf` — единственный русскоязычный PDF Common Files (Getting Started Guide TOOLKIT); остальные PDF — en (configoptions, flex, install, readme, whatsnew, toolkit_help — в `help\common` и `help\usascii`).

## 4. Правила чтения

- `D:\PTC` строго READ-ONLY; html — текстовые, читать можно; PDF — только по списку имён из отчёта; бинарники (`x86e_win64`, `.lib`) — текстовый поиск запрещён (`crash\SKILL_crash_creo-text-not-binary.md`).
- Связка с живым API дома: CREOSON (`Creo\CREOSON\`) работает поверх JLINK, не поверх этих PDF — факты из PDF не приравнивать к поведению CREOSON.

=== END ===
