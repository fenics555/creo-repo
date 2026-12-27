---
name: ide_cline_context_mechanism
system: repo
description: Как Cline грузит ПРАВИЛА и СКИЛЛЫ в контекст модели (раскопано в extension.js 4.1.24). Нужно для своего механизма.
when: механизм правил, подгрузка скиллов, как клин читает rules, use_skill, контекст модели, свой загрузчик
priority: critical
date: 15.10.2026
executor: Cline
---

# МЕХАНИЗМ CLINE: правила и скиллы (раскопано 15.10.2026)

Источник: `C:\Users\<User>\.vscode\extensions\saoudrizwan.claude-dev-4.1.24\dist\extension.js` (26 МБ).
Индекс направления — [ref](references/ide_cline_context_mechanism_conclusions_ref.md).

> Нарезка F-3 (проход 11, 27.12.2026): справочные массивы и полные тексты — дословно в `references/`; здесь — ядра и красные линии. Дословные заголовки — в ref.

## Оглавление (references)
- [1. ЧТО И ГДЕ ИЩЕТ](#1-что-и-где-ищет) ([ref](references/ide_cline_context_mechanism_lookup_ref.md))
- [2. КАК ОБРАБАТЫВАЕТ](#2-как-обрабатывает) ([ref](references/ide_cline_context_mechanism_processing_ref.md))
- [3. ЧТО ПОПАДАЕТ В СИСТЕМНЫЙ ПРОМПТ](#3-что-попадает-в-системный-промпт) ([ref](references/ide_cline_context_mechanism_processing_ref.md))
- [3А. ТОЧНЫЙ ШАБЛОН ПРОМПТА CLINE (обновлено 27.11.2026, extension.js 4.1.28)](#3а-точный-шаблон-промпта-cline-обновлено-27112026-extensionjs-4128) ([ref](references/ide_cline_context_mechanism_blocks_ref.md))
- [ПОДТВЕРЖДЕНО СТЕНДОМ (15.10.2026, gemma4)](#подтверждено-стендом-15102026-gemma4) ([ref](references/ide_cline_context_mechanism_tables_ref.md))
- [3Б. МЕХАНИЗМ АГЕНТА tools\agent\loop.py build_system УЖЕ ЕСТЬ (15.10.2026)](#3б-механизм-агента-toolsagentlooppy-build_system-уже-есть-15102026) ([ref](references/ide_cline_context_mechanism_tables_ref.md))
- [Сравнение трёх механизмов](#сравнение-трёх-механизмов) ([ref](references/ide_cline_context_mechanism_tables_ref.md))
- [3В. ЭТАЛОННЫЙ ШАБЛОН ДЛЯ ПРИМЕНЕНИЯ (собран 15.10.2026) по образцу Cline](#3в-эталонный-шаблон-для-применения-собран-15102026-по-образцу-cline) ([ref](references/ide_cline_context_mechanism_etalon_ref.md))
- [ПОРЯДОК СБОРКИ 7 блоков как в Cline whi.ACT rNu](#порядок-сборки-7-блоков-как-в-cline-whiact-rnu) ([ref](references/ide_cline_context_mechanism_etalon_ref.md))
- [ГОТОВЫЙ ТЕКСТ (адаптация под дом; применять как есть)](#готовый-текст-адаптация-под-дом-применять-как-есть) ([ref](references/ide_cline_context_mechanism_etalon_ref.md))
- [ЧЕМ ОТЛИЧАЕТСЯ ОТ ТЕКУЩЕГО СТЕНДА](#чем-отличается-от-текущего-стенда) ([ref](references/ide_cline_context_mechanism_tables_ref.md))
- [4. КАК МОДЕЛЬ ПОЛУЧАЕТ СКИЛЛЫ ЧЕРЕЗ ИНСТРУМЕНТ](#4-как-модель-получает-скиллы-через-инструмент) ([ref](references/ide_cline_context_mechanism_blocks_ref.md))
- [5. АРХИТЕКТУРА (итог)](#5-архитектура-итог) ([ref](references/ide_cline_context_mechanism_tables_ref.md))
- [6. ПРАВИЛА ДОМА (решение владельца, 15.10.2026) не обсуждать заново](#6-правила-дома-решение-владельца-15102026-не-обсуждать-заново) ([ref](references/ide_cline_context_mechanism_law_ref.md))
- [6А. ПОДТВЕРЖДЕНО ПРОГОНОМ (15.10.2026, gemma4, живой закон)](#6а-подтверждено-прогоном-15102026-gemma4-живой-закон) ([ref](references/ide_cline_context_mechanism_tables_ref.md))
- [8. РАБОЧАЯ СХЕМА ДОМА (финал, 15.10.2026)](#8-рабочая-схема-дома-финал-15102026) ([ref](references/ide_cline_context_mechanism_schema_ref.md))
- [9. ЧТО ИЗМЕНИТЬ В СКИЛЛАХ ПО ЭТОМУ РЕШЕНИЮ](#9-что-изменить-в-скиллах-по-этому-решению) ([ref](references/ide_cline_context_mechanism_schema_ref.md))

## 1. ЧТО И ГДЕ ИЩЕТ
Ядро: правила — ФАЙЛ `<workspacePath>\.clinerules`; скиллы — `.clinerules\skills\`. Полный §1 — [ref](references/ide_cline_context_mechanism_lookup_ref.md)

## 2. КАК ОБРАБАТЫВАЕТ
Ядро: типы rule/skill/workflow, реестр, переключатели. Полный §2 — [ref](references/ide_cline_context_mechanism_processing_ref.md)

## 3. ЧТО ПОПАДАЕТ В СИСТЕМНЫЙ ПРОМПТ
Ядро: правила подставляются в промпт текстом, автоматически. Полный §3 — [ref](references/ide_cline_context_mechanism_processing_ref.md)

## 3А. ТОЧНЫЙ ШАБЛОН ПРОМПТА CLINE (обновлено 27.11.2026, extension.js 4.1.28)

8 плейсхолдеров, 12 блоков, механизм — [ref](references/ide_cline_context_mechanism_blocks_ref.md)

**🔴 ГЛАВНОЕ — что Cline подкидывает от себя:** честность, параллелизм, проактивность, tool-calls до конца, исключение. Полный §3А — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

### ЧТО ЭТО ЗНАЧИТ ДЛЯ НАС (выводы)
Ядро: роль — первой строкой, обряд задан В ШАБЛОНЕ, `{{CLINE_RULES}}` — В КОНЦЕ промпта. Полный §3А — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

### ПОДТВЕРЖДЕНО СТЕНДОМ (15.10.2026, gemma4)
полный §3А — [ref](references/ide_cline_context_mechanism_tables_ref.md), вывод — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

## 3Б. МЕХАНИЗМ АГЕНТА tools\agent\loop.py build_system УЖЕ ЕСТЬ (15.10.2026)
**Живой код** `D:\AI\tools\agent\loop.py:210–273`, функция `build_system(mode, question)`. Собирает системный промпт:
полный §3Б — [ref](references/ide_cline_context_mechanism_tables_ref.md)

### Сравнение трёх механизмов
полный §3Б — [ref](references/ide_cline_context_mechanism_tables_ref.md)
Ядро: у Агента богаче; недостаёт явной строки обряда. Полный §3Б — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

## 3В. ЭТАЛОННЫЙ ШАБЛОН ДЛЯ ПРИМЕНЕНИЯ (собран 15.10.2026) по образцу Cline
Ядро: наш промпт повторяет порядок Cline; шаблон — эталон, применяется к Агенту и стенду. Полный §3В — [ref](references/ide_cline_context_mechanism_conclusions_ref.md), [ref](references/ide_cline_context_mechanism_etalon_ref.md)

### ПОРЯДОК СБОРКИ (7 блоков, как в Cline whi.ACT rNu)
полный §3В — [ref](references/ide_cline_context_mechanism_etalon_ref.md)

### ГОТОВЫЙ ТЕКСТ (адаптация под дом; применять как есть)
полный §3В — [ref](references/ide_cline_context_mechanism_etalon_ref.md)

### ЧЕМ ОТЛИЧАЕТСЯ ОТ ТЕКУЩЕГО СТЕНДА
полный §3В — [ref](references/ide_cline_context_mechanism_tables_ref.md)
полный §3В — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

## 4. КАК МОДЕЛЬ ПОЛУЧАЕТ СКИЛЛЫ ЧЕРЕЗ ИНСТРУМЕНТ
Ядро: скиллы НЕ грузятся в промпт целиком — модель запрашивает `use_skill(<имя>)`. Полный §4 — [ref](references/ide_cline_context_mechanism_blocks_ref.md), [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

## 5. АРХИТЕКТУРА (итог)
Ядро: ПРАВИЛА — в промпт авто; СКИЛЛЫ — по запросу. Полный §5 — [ref](references/ide_cline_context_mechanism_tables_ref.md)

## 6. ПРАВИЛА ДОМА (решение владельца, 15.10.2026) не обсуждать заново
Ядро (красные линии): `.clinerules` — ФАЙЛ, папку `skills\` не создавать; сборщиков промпта нет; правки закона только через владельца; закон — живой файл, не стенд. Полный §6 — [ref](references/ide_cline_context_mechanism_law_ref.md)

## 6А. ПОДТВЕРЖДЕНО ПРОГОНОМ (15.10.2026, gemma4, живой закон)
полный §6А — [ref](references/ide_cline_context_mechanism_tables_ref.md)
Ядро: правило должно быть ПОДСТАВЛЕНО В ПРОМПТ ТЕКСТОМ. Полный §6А — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

## 7. ОШИБКИ, КОТОРЫЕ МЫ СДЕЛАЛИ (вывод)
Ядро: ручное копирование закона = эмуляция; свой `build_context.ps1`/`use_skill` отменён. Полный §7 — [ref](references/ide_cline_context_mechanism_conclusions_ref.md)

## 8. РАБОЧАЯ СХЕМА ДОМА (финал, 15.10.2026)
полный §8 — [ref](references/ide_cline_context_mechanism_schema_ref.md)

## 9. ЧТО ИЗМЕНИТЬ В СКИЛЛАХ ПО ЭТОМУ РЕШЕНИЮ
полный §9 — [ref](references/ide_cline_context_mechanism_schema_ref.md)


