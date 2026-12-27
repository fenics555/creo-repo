---
name: creo_plmreader
system: Creo
description: "Use when: SKILL: CREO plmreader — ПЛМ-РИДЕР: АРХИТЕКТУРА, БАЗА, ЗНАНИЯ, ГРАБЛИ"
when: SKILL, CREO, plmreader, ПЛМ-РИДЕР, АРХИТЕКТУРА, БАЗА
date: 24.12.2026
---

# SKILL: `CREO_plmreader` — ПЛМ-РИДЕР: АРХИТЕКТУРА, БАЗА, ЗНАНИЯ, ГРАБЛИ

> Нарезка батчем F-3 (проход 4, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.
## Оглавление (references)
- [plmreader_start_and_architecture_ref.md](references/plmreader_start_and_architecture_ref.md) — §1–§2 (запись файла, красная линия «шару Z: не трогаем», архитектура, три железных правила, правило двух сканеров)
- [plmreader_schema_and_creao_findings_ref.md](references/plmreader_schema_and_creao_findings_ref.md) — §3–§4 (+ блоки «ЧТЕНИЕ #UGC_TOC», «ЧИСЛА», «КОДИРОВКИ»)
- [plmreader_grabli_and_code_rules_ref.md](references/plmreader_grabli_and_code_rules_ref.md) — §5–§6 (6.1–6.11)
- [plmreader_plan_graph_and_measurements_ref.md](references/plmreader_plan_graph_and_measurements_ref.md) — §7–§11 (+ блоки «БОЕВАЯ БАЗА И САЙТ — ЗАМЕРЫ», «Рабочий путь VRML→S3D», «S3D4 ЧИСТЫМ J-LINK, БЕЗ CREOSON»)

## 1. ЧТО ЭТО И ГДЕ ЖИВЁТ (полный §1 — [ref](references/plmreader_start_and_architecture_ref.md))
## 2. АРХИТЕКТУРА: 4 ИНСТРУМЕНТА (write-isolation) (полный §2 — [ref](references/plmreader_start_and_architecture_ref.md))
## 3. СХЕМА БАЗЫ (19 таблиц) (полный §3 — [ref](references/plmreader_schema_and_creao_findings_ref.md))
## 4. ОТКРЫТИЯ ПО CREO (то, что раньше жило в комментариях `engine.py`) (полный §4 — [ref](references/plmreader_schema_and_creao_findings_ref.md))
## 5. ГРАБЛИ (те, что раньше жили в комментариях кода) (полный §5 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
## 6. ПРАВИЛА КОДА (закон владельца, 30.10.2026) (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.1. КОММЕНТАРИИ — ДВА РАЗНЫХ ВИДА (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.2. БЕСШОВНОСТЬ: НОВЫЙ КОД — ОТДЕЛЬНЫМ БЛОКОМ (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.3. ОБНОВЛЕНИЕ ЧЕРЕЗ GITHUB — БЕСШОВНОЕ (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.4. РАЗМЕР КОДА — НЕ САМОЦЕЛЬ (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.5. НОВЫЙ КАНАЛ = НОВАЯ ФУНКЦИЯ В СКАНЕРЕ (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.6. 🔴 ПЕРЕНОСИМОСТЬ ИНСТРУМЕНТА (закон владельца, 30.10.2026) (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.7. ГРАБЛИ ПРАВКИ КОДА (мои, 30.10.2026) (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.9. ТЕСТЫ — ПЕСОЧНИЦА `%TEMP%` (conftest, 17.12.2026) (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.10. ПЛАНИРОВЩИК В HTTP-РЕЖИМЕ: ТИКАЕТ, НО БАЗУ `Z:` НЕ ПИШЕТ (факты 21.12.2026, слово владельца) (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.11. ПРАВИЛО: ДОМ ПЕРЕД ИМПОРТОМ ПРОЕКТА-ХОЗЯИНА (слово владельца, 22.12.2026, dir=BRIDGE_PURE_EXPLORER_PLUS_AND_PLM_NAV) (полный §6 — [ref](references/plmreader_grabli_and_code_rules_ref.md))
### 6.8. 🔴 ПОДНИМАТЬ ВЕРСИЮ ПРИ ЛЮБОМ ИЗМЕНЕНИИ КОДА! (30.10.2026) (полный §6 — [ref](references/plmreader_plan_graph_and_measurements_ref.md))
## 7. ПЛАН ПЕРЕХОДА (этапы) (полный §7 — [ref](references/plmreader_plan_graph_and_measurements_ref.md))
## 8. ЧТО ЧИТАТЬ (маршрут для следующей ноги) (полный §8 — [ref](references/plmreader_plan_graph_and_measurements_ref.md))
## 9. RELEASE-ЧЕКЛИСТ V228 (09.12.2026) (полный §9 — [ref](references/plmreader_plan_graph_and_measurements_ref.md))
## 10. ПОЛНЫЙ ГРАФ СВЯЗЕЙ — ТОЧНЫЕ ФОРМУЛЫ (перенесено из `Python\SKILL_python_plm_reader_commands.md`, 19.12.2026, слово владельца) (полный §10 — [ref](references/plmreader_plan_graph_and_measurements_ref.md))
## 11. ДВА КЛАССА ПРОИЗВОДСТВА: ЛИТЬЁ vs МЕХООБРАБОТКА (перенесено из `Python\SKILL_python_plm_reader_commands.md`, 19.12.2026) (полный §11 — [ref](references/plmreader_plan_graph_and_measurements_ref.md))