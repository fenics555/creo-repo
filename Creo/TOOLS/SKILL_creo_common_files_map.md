---
name: creo_common_files_map
system: Creo
description: Use when: нужно найти, что лежит в D:\PTC\CREO13\Creo 13.4.1.0\Common Files — карта 39 подпапок, библиотеки afx/ifx/mfg_cmdsyn, шаблоны/форматы/symbols, текстовые словари. READ-ONLY.
when: Common Files, 39 подпапок, afx, ifx, mfg_cmdsyn, formats, protable, graphic-library, manikin, udfs, шаблоны Creo, словари, инвентарь
priority: high
date: 15.12.2026
executor: Kilo
---

# Карта `Common Files` Creo 13.4.1.0 (39 подпапок, READ-ONLY)

Счётчики — 15.12.2026, полная таблица с деталями: `D:\AI\tmp\log\reports\REPORT_creo_common_files_2026-12-15.md`. Источник неизменный: `D:\PTC\CREO13\Creo 13.4.1.0\Common Files\`.

## Справочные библиотеки (ценное для КБ)

| Папка | Файлов | Что |
|---|---|---|
| `modchk` | 354 | ModelCHECK — см. `STANDARDS\SKILL_creo_modelcheck_common_files.md` |
| `tol_tables` | 58 | 58 `.ttl` посадок ISO (`iso\`, hole/shaft a…zc) — бинарные |
| `symbols` | 110 | 98 стандартных `.sym` + 11 `.mnu`: targets, surffins, balloons, weld (iso/ansi), library_syms |
| `formats` | 9 | стандартные рамки: a…e.frm, ecoform/idxform/subform.frm + `prodiagram.dtl` |
| `creo_standards` | 125 | шаблоны a…a4 `.drw`/`.frm`/`.dtl`/`.mtl` |
| `templates` | 146 | `tm\` + чертежи a…c/a0…a4 + direct_asm `.asm` |
| `protable` | 52 | ресурсы табличного движка: ptb*.res/txt, tabmsg(_mfg/_ttl/_wld), config_lay.txt |
| `afx` | 5183 | библиотека стальных конструкций: конфигурации (afx_options.xml, staad/sdnf section_translation, beam_end_cope), drawing_formats, parts, demo |
| `ifx` | 1957 | Creo Intelligent Fastener: catalogs, fastener_data/templates/icons, udfs, 92 `.mnu` |
| `mfg_cmdsyn` / `mfg_cmdsyn_ai` | 25/21 | UGC-синонимы команд MFG: пары `.syn`+`.def` (cycles, probe_setup, sync_pt…) + cmdsyn.ndx |
| `text` | 12917 | словари/ресурсы по языкам: bend_tables, drills, center_drills, crosshatch, fonts, aec_data, cabling_data, generative_design, 3d-printing; `.tpm`×350, `.cmp`×359, `.txt`×349 |
| `graphic-library` | 217 | appearances/hdri/textures/scenes, `.dmt`×43 |
| `demos` | 19 | примеры моделей: crank_shaft, piston_head, four_bar.asm, cam_follower.asm |

## API и документация

| Папка | Файлов | Что |
|---|---|---|
| `protoolkit` | 21032 | TOOLKIT C: 505 `.h`, 408 `.c` примеров, online_help 10025 html, `protk.dat`, русское GSG PDF —см. `API\SKILL_creo_sdk_examples_common_files.md` |
| `otk` | 508 | заголовки otk_cpp/otk_java |
| `otk_cpp_doc` / `otk_java_doc` | 5543/5491 | полные HTML-доки OTK |
| `otk_java_free` | 221 | примеры+exercises Java |
| `creojs` / `weblink` / `vbapi` | 2988/3218/3245 | online_help + примеры (jscript / .vb) + PDF-руководства |
| `help` | 42 | PDF-руководства (configoptions, toolkit_help, flex, install, readme, whatsnew) |
| `html` | 17 | XSL-шаблоны DataQ (сервисные) |

## Служебное (не для чтения «в лоб»)

`applications` (29669 — приложения, 10 PDF), `apps` (617), `apps_data` (2626 — mfg/mold/weld_data, schools_adv), `bin` (15 — pim), `libs` (692), `manifests` (13 — cmfx), `manikin_lite` (309 — эргономика), `interconnect_app` (68), `intudfs` (19), `proe` (6507 — наследие), `proole` (2), `PRO_APPT` (21), `usrprog` (1), `includes` (1), `x86e_win64` (2182 — бинарники платформы). Бинарники — текстовый поиск запрещён (`crash\SKILL_crash_creo-text-not-binary.md`).

## Правила

- `D:\PTC` строго READ-ONLY (план `PLAN_CREO_HELP_KNOWLEDGE.md`, сохранён в `D:\AI\Старые правила\`); запись/ПУРГЕ запрещены.
- Чтение текстовых файлов — можно; PDF — только по списку имён; бинарники (`.ttl`, `.lib`, `x86e_win64`) — не текстовить.
- Факты по конкретной проверке ModelCHECK / символу / таблице — брать из содержимого файла, не по имени (`.clinerules` §3.5).

=== END ===
