name: CREO_MFG_feeds_speeds
system: Creo
description: Use when: режимы резания Creo NC — как штатно считается n и F из Vc, fz, z, D
when: feeds, speeds, surface speed, подача на зуб, SPINDLE_SPEED, CUT_FEED, tpm
priority: high

# АВТОРАСЧЁТ РЕЖИМОВ (по справке Creo NC)

1) Место настройки: `Производство > Настройка станка > Параметр интерфейса пользователя` (Help `nc\about_manufacturing_parameters.html`). Типы параметров: Подача и скорости, Глубина реза и припуски, Движения резания, Движения вреза/отвода, Параметры станка.
2) **Штатный механизм формул**: значением NC-параметра может быть математическое выражение с параметрами инструмента (Help-пример: `STEP_OVER = CUTTER_DIAM/2` — изменение Ø автоматически обновляет). В `Уравнения (Relations)` определяются сложные взаимосвязи.
3) Карточка инструмента (`.tpm`/Tool Setup) хранит по каждому материалу пары:
   - `TOOL_ROUGH_SURFACE_SPEED` / `TOOL_FINISH_SURFACE_SPEED` (Vc),
   - `TOOL_ROUGH_FEED_PER_UNIT` / `TOOL_FINISH_FEED_PER_UNIT` (fz),
   - `TOOL_ROUGH_FEED_RATE` / `TOOL_FINISH_FEED_RATE` (F),
   - `TOOL_ROUGH_SPINDLE_RPM` / `TOOL_FINISH_SPINDLE_RPM` (n),
   - глубины: `TOOL_ROUGH_AXIAL_DEPTH/RADIAL_DEPTH` (ap/ae), `NUM_OF_TEETH` (z), `CUTTER_DIAM` (D).
4) Данные `.tpm` **не применяются автоматически** — нужен `Править > Копия из инструмента (Copy From Tool)` (Help `nc\using_the_cutting_data_supplied_for_the_tool.html`). Уравнение в шаблоне/дереве параметров вида `CUT_FEED = TOOL_ROUGH_FEED_RATE` обновляется при смене инструмента или данных режима (Help, строки 159–161) — это штатный авто-пересчёт.
5) Канонические формулы для шаблонов MFG (записывать как выражения параметров):
   - `n = 1000 * Vc / (pi * D)` (Vc м/мин, D мм) или в Relations: `SPINDLE_SPEED = TOOL_ROUGH_SURFACE_SPEED * 12 / (pi * CUTTER_DIAM)` для English-карточек;
   - `F = n * z * fz` → `CUT_FEED = SPINDLE_SPEED * NUM_OF_TEETH * TOOL_ROUGH_FEED_PER_UNIT`;
   - `PLUNGE_FEED`/`RETRACT_FEED` — задать отдельными значениями (F/2 и F), не наследовать blindly.
6) Коррекция на вылет (по справке Relations допустимы выражения): при L/D > 4 — Vc ×0.7, fz ×0.6; L/D > 6 — ×0.5. Записывать как локальное соотношение шага (см. `SKILL_CREO_MFG_relations_templates.md`), а не как статические числа.
7) Нормы для карточек (технологический минимум, твёрдый сплав): P (сталь) Vc 80–120 м/мин, fz 0.08–0.12; K (алюминий) Vc 250–400, fz 0.10–0.15, ap ≤ 0.4·D; N (пластик) Vc 150–300, fz 0.15–0.3; S/H — по паспорту инструмента. Раздельные строки черновая/чистовая обязательны (`ROUGH_`/`FINISH_` поля каталога).
