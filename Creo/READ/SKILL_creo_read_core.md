---
name: creo-read-core
system: Creo
description: ЯДРО формата файла Creo — контейнер, секции, оглавление, числа (3 формы), история, метки времени, параметры, роли. База для всех частей чтения «в лоб»
when: читать файл Creo в лоб, #UGC, UGC_TOC, секции файла, число упакованное, история файла, метка времени, параметры модели, роль файла
priority: critical
date: 03.10.2026
---
# ЯДРО: КАК УСТРОЕН ФАЙЛ CREO (все части чтения держатся на этом)

> Нарезка F-3 (проход 7, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.

## Оглавление (references)
- [creo_read_core_container_and_field_law_ref.md](references/creo_read_core_container_and_field_law_ref.md) — §1–§2, §2б
- [creo_read_core_grabli_and_parsing_rules_ref.md](references/creo_read_core_grabli_and_parsing_rules_ref.md) — §8 (ГРАБЛИ ФАЗЫ) + §3–§7
- [creo_read_core_byte_marking_and_contracts_ref.md](references/creo_read_core_byte_marking_and_contracts_ref.md) — §8 (БАЙТНЫЕ ПРАВИЛА РАЗМЕТКИ) + §9–§11
- [creo_read_core_codec_machining_and_mass_ref.md](references/creo_read_core_codec_machining_and_mass_ref.md) — §12–§15

## 1. КОНТЕЙНЕР И ТИПЫ (полный §1 — [ref](references/creo_read_core_container_and_field_law_ref.md))
## 2. СЕКЦИИ И ОГЛАВЛЕНИЕ `#UGC_TOC` (полный §2 — [ref](references/creo_read_core_container_and_field_law_ref.md))
## 2б. ⚡ ЗАКОН ПОЛЯ — база любого разбора (вскрыт 03.10.2026, проверено на 2 моделях) (полный §2б — [ref](references/creo_read_core_container_and_field_law_ref.md))
## 8. ГРАБЛИ ФАЗЫ (03.10.2026 — из замечания владельца) (полный §8 — [ref](references/creo_read_core_grabli_and_parsing_rules_ref.md))
## 3. ЧИСЛА — ТРИ ФОРМЫ (главная ловушка) (полный §3 — [ref](references/creo_read_core_grabli_and_parsing_rules_ref.md))
## 4. ИСТОРИЯ ИЗМЕНЕНИЙ (внутри файла, сервер не нужен) (полный §4 — [ref](references/creo_read_core_grabli_and_parsing_rules_ref.md))
## 5. ПАРАМЕТРЫ (полный §5 — [ref](references/creo_read_core_grabli_and_parsing_rules_ref.md))
## 6. РОЛИ МОДЕЛИ (только по содержимому, НЕ по имени файла) (полный §6 — [ref](references/creo_read_core_grabli_and_parsing_rules_ref.md))
## 7. ПРАВИЛА РАЗБОРА (полный §7 — [ref](references/creo_read_core_grabli_and_parsing_rules_ref.md))
## 8. БАЙТНЫЕ ПРАВИЛА РАЗМЕТКИ (полный §8 — [ref](references/creo_read_core_byte_marking_and_contracts_ref.md))
## 9. ДОКАЗАННЫЕ БАЙТОВЫЕ КОНТРАКТЫ (МАССОВЫЙ АУДИТ 6436 МОДЕЛЕЙ) (полный §9 — [ref](references/creo_read_core_byte_marking_and_contracts_ref.md))
## 10. АДРЕСНОЕ ЧТЕНИЕ ЧЕРЕЗ ВЕРХНЮЮ КАРТУ #UGC_TOC (ЭТАЛОННЫЙ МЕТОД) (полный §10 — [ref](references/creo_read_core_byte_marking_and_contracts_ref.md))
## 11. ПОЛНАЯ КАРТА ПОКРЫТИЯ ФОРМАТА #UGC:2 (ФИНАЛЬНЫЙ ИТОГ) (полный §11 — [ref](references/creo_read_core_byte_marking_and_contracts_ref.md))
## 12. ФИНАЛЬНЫЕ 4% ФОРМАТА: СПЕЦСИМВОЛЫ ШРИФТА, РАЗДЕЛИТЕЛЬ `0xF7` И АРХИВНЫЕ ФАЙЛЫ `ver 1421` (полный §12 — [ref](references/creo_read_core_codec_machining_and_mass_ref.md))
## 13. УНИВЕРСАЛЬНЫЙ КОДЕК ЧИСЕЛ И 3D-ГАБАРИТ (`Bounding Box`) ИЗ `outline` (полный §13 — [ref](references/creo_read_core_codec_machining_and_mass_ref.md))
## 14. РЕЖИМЫ РЕЗАНИЯ ЧПУ, РЕЗЬБЫ, МАССИВЫ И ИНЕРЦИЯ (`cg` / `inertia`) (полный §14 — [ref](references/creo_read_core_codec_machining_and_mass_ref.md))
## 15. РАСЧЁТНАЯ МАССА (`volume * density`), ИНСТРУМЕНТ ЧПУ И ЛИСТОВОЙ МЕТАЛЛ (полный §15 — [ref](references/creo_read_core_codec_machining_and_mass_ref.md))
