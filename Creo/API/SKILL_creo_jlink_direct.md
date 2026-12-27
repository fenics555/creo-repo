---
name: creo-jlink-direct
system: Creo
description: Use when: нужно УПРАВЛЯТЬ Creo напрямую из программы (Java/JLINK, pfc*), без CREOSON — подключиться к Creo, писать программку/утилиту, читать параметры/массу, экспортировать
when: jlink, j-link, java, pfcasync, pfc, otk_java_free, прямое управление, программка, утилита, приложение, programmatic, без creoson, com.ptc.pfc, otk
priority: high
date: 22.09.2026
---

# ПРЯМОЕ УПРАВЛЕНИЕ CREO ИЗ ПРОГРАММЫ (JLINK / `pfc*`) — БЕЗ CREOSON

> Нарезка F-3 (проход 5, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.
## Оглавление (references)
- [jlink_direct_channel_and_env_ref.md](references/jlink_direct_channel_and_env_ref.md) — вводная, «Когда JLINK, а когда CREOSON», «СРЕДА», «ПОДКЛЮЧЕНИЕ / ЗАПУСК / ЗАВЕРШЕНИЕ»
- [jlink_direct_exploded_recipes_and_api_ref.md](references/jlink_direct_exploded_recipes_and_api_ref.md) — «pfcAssembly: состояния разнесения (ExplodedState)», «РЕЦЕПТЫ», «КАРТА API», «ЭКСПОРТ/ИМПОРТ» (+ ### рабочие рецепты/сигнатуры), «ПРИМЕРЫ PTC», «КАК САМОМУ РАЗВЕДАТЬ ЛЮБОЙ МЕТОД»
- [jlink_direct_pdf_and_dtl_ref.md](references/jlink_direct_pdf_and_dtl_ref.md) — «PDF ИЗ ЧЕРТЕЖА — ГЛАВНАЯ РУТИНА ДОМА», «НАСТРОЙКА ПРАВИЛЬНОГО PDF», «DETAIL-ОПЦИИ ЧЕРТЕЖА (.dtl)», «РУТИНА «PDF РЯДОМ С ЧЕРТЕЖОМ»»
- [jlink_direct_grabli_tool_and_s3d4_ref.md](references/jlink_direct_grabli_tool_and_s3d4_ref.md) — «CREOSON ИЛИ БЕЗ НЕГО», «ГРАБЛИ», «ГОТОВЫЙ ИНСТРУМЕНТ ДОМА», «ФАЙЛЫ», «СЕССИЯ И ИМЕНА МОДЕЛЕЙ», «КОНВЕЙЕР S3D4 БЕЗ CREOSON»

## Когда JLINK, а когда CREOSON (полный раздел — [ref](references/jlink_direct_channel_and_env_ref.md))
## СРЕДА (без этого `UnsatisfiedLinkError: Can't find dependent libraries`) (полный раздел — [ref](references/jlink_direct_channel_and_env_ref.md))
## ПОДКЛЮЧЕНИЕ / ЗАПУСК / ЗАВЕРШЕНИЕ (полный раздел — [ref](references/jlink_direct_channel_and_env_ref.md))
## pfcAssembly: состояния разнесения (ExplodedState) — факты 18.12.2026 (`javap`) (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
## РЕЦЕПТЫ (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
## КАРТА API: 717 классов (`otk_methods.txt`, 4159 строк) (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
## ЭКСПОРТ/ИМПОРТ: 69 классов `*Export*` (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
### Рабочий рецепт экспорта — ПРОВЕРЕНО ЖИВЬЁМ (22.09.2026) (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
### Варианты `_Create` (точные сигнатуры из `javap`) (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
## ПРИМЕРЫ PTC (готовые образцы!) (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
## КАК САМОМУ РАЗВЕДАТЬ ЛЮБОЙ МЕТОД (методология дома) (полный раздел — [ref](references/jlink_direct_exploded_recipes_and_api_ref.md))
## PDF ИЗ ЧЕРТЕЖА — ГЛАВНАЯ РУТИНА ДОМА (проверено живьём 23.09.2026) (полный раздел — [ref](references/jlink_direct_pdf_and_dtl_ref.md))
## НАСТРОЙКА ПРАВИЛЬНОГО PDF — КОНФИГ ДОМА (проверено 23.09.2026) (полный раздел — [ref](references/jlink_direct_pdf_and_dtl_ref.md))
## DETAIL-ОПЦИИ ЧЕРТЕЖА (.dtl): ЧТО МОЖЕТ JLINK — ПРОВЕРЕНО 23.09.2026 (полный раздел — [ref](references/jlink_direct_pdf_and_dtl_ref.md))
## РУТИНА «PDF РЯДОМ С ЧЕРТЕЖОМ» (проверено на боевой папке) (полный раздел — [ref](references/jlink_direct_pdf_and_dtl_ref.md))
## CREOSON ИЛИ БЕЗ НЕГО (полный раздел — [ref](references/jlink_direct_grabli_tool_and_s3d4_ref.md))
## ГРАБЛИ (полный раздел — [ref](references/jlink_direct_grabli_tool_and_s3d4_ref.md))
## ГОТОВЫЙ ИНСТРУМЕНТ ДОМА (полный раздел — [ref](references/jlink_direct_grabli_tool_and_s3d4_ref.md))
## ФАЙЛЫ (полный раздел — [ref](references/jlink_direct_grabli_tool_and_s3d4_ref.md))
## СЕССИЯ И ИМЕНА МОДЕЛЕЙ — ЖИВЫЕ ОШИБКИ 22.12.2026 (VRML для PLM/сайта) (полный раздел — [ref](references/jlink_direct_grabli_tool_and_s3d4_ref.md))
## КОНВЕЙЕР S3D4 БЕЗ CREOSON (слово владельца 22.12.2026: CREOSON не использовать) (полный раздел — [ref](references/jlink_direct_grabli_tool_and_s3d4_ref.md))
