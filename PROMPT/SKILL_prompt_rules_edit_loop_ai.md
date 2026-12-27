---
name: prompt_rules_edit_loop_ai
system: PROMPT
description: ЛОГИКА (не автоматизация) поиска правок правил дома: диагноз узла → ОДНА гипотеза → локальный прогон целевой пробы на 2 моделях → кандидат/отброс → СВОД → полный прогон. Ведёт ИИ (нога), стенд даёт метрики.
when: улучшение .clinerules; провал узла в прогоне; «как искать правки правил»; цикл правок; отбор кандидатов в живой закон
priority: critical
executor: Cline
date: 14.10.2026
---

# ЛОГИКА ПОИСКА ПРАВОК ПРАВИЛ (AI-цикл) — 14.10.2026

> Нарезка F-3 (проход 9, 27.12.2026): дословные факты, команды, пути и красные линии — в `references/`; здесь — маршрут и TOC-mapping.

## Оглавление (references)
- [prompt_edit_loop_and_redlines_ref.md](references/prompt_edit_loop_and_redlines_ref.md) — §1–§4
- [prompt_levers_and_key_ref.md](references/prompt_levers_and_key_ref.md) — §5–§6
- [prompt_interrogation_and_selfreport_ref.md](references/prompt_interrogation_and_selfreport_ref.md) — §8–§11
- [prompt_ritual_and_test_rules_ref.md](references/prompt_ritual_and_test_rules_ref.md) — §13–§18

## 1. Принцип
> Дословный текст — [A](references/prompt_edit_loop_and_redlines_ref.md).

## 2. Цикл правок (7 шагов)
> Дословный текст — [A](references/prompt_edit_loop_and_redlines_ref.md).

## 3. Что даёт ускорение
> Дословный текст — [A](references/prompt_edit_loop_and_redlines_ref.md).

## 4. Чего НЕ делать
> Дословный текст — [A](references/prompt_edit_loop_and_redlines_ref.md).

## 5. Рычаги, найденные 14.10.2026 (узел `T12c/T12b` — «маршрут скиллов»)
> Дословный текст — [B](references/prompt_levers_and_key_ref.md).

## 6. «Ключик» к упорной модели (laguna / gpt-oss) — гипотеза 14.10.2026
> Дословный текст — [B](references/prompt_levers_and_key_ref.md).

## 8. ПРОТОКОЛ ДОПРОСА И ОЦЕНКИ (метод владельца, 14.10.2026) — «выдумала или реально сделала»
> Дословный текст — [C](references/prompt_interrogation_and_selfreport_ref.md).

## 9. ГЛАВНЫЙ ФАКТ О МОДЕЛЯХ (probe_0, 14.10.2026) — «не выдумывают, но не видят своих действий»
> Дословный текст — [C](references/prompt_interrogation_and_selfreport_ref.md).

## 11. ЗАКОН ДОПРОСА (найдено 14.10.2026, опыт probe_0) — «допрос о ДЕЙСТВИЯХ только В СЕССИИ»
> Дословный текст — [C](references/prompt_interrogation_and_selfreport_ref.md).

## 13. РИТУАЛ «ПОЧЕМУ» — ФОРМА ВАЖНА (probe_6, 14.10.2026)
> Дословный текст — [D](references/prompt_ritual_and_test_rules_ref.md).

## 14. УЖИМАНИЕ ЗАКОНА (правило владельца, 14.10.2026 — ИСПРАВЛЕНО)
> Дословный текст — [D](references/prompt_ritual_and_test_rules_ref.md).

## 15. ТЕСТ ЗАКОНА — ПРАВИЛА ПОСТАНОВКИ (владелец, 14.10.2026) — ОБЯЗАТЕЛЬНО
> Дословный текст — [D](references/prompt_ritual_and_test_rules_ref.md).

## 17. ТЕСТ 0 — ПРОМПТ, ЗАСТАВЛЯЮЩИЙ ЧИТАТЬ ЗАКОН (решение владельца, 14.10.2026)
> Дословный текст — [D](references/prompt_ritual_and_test_rules_ref.md).

## 18. Проба
> Дословный текст — [D](references/prompt_ritual_and_test_rules_ref.md).
