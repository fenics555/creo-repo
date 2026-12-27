---
name: audit-program
system: АУДИТ
description: Аудит одной программы дома (не всего дома): суть — одна база, одни настройки, нет лишнего; карта «куда пишет и откуда читает»; живая проверка всех ручек включая окно; тяжёлое — по факту, мусор — сразу
when: аудит программы, проверка инструмента, что куда пишет, настройки в одном месте, проверка вызовов, плата, карта путей
---

# АУДИТ ПРОГРАММЫ (не дома)

Двойник `SKILL_audit_protocol.md`, но предмет — **одна программа** (`D:\AI\tools\agent\<имя>`),
а не дом. Здесь — **принципы**, а не жёсткий список: у каждой программы своя специфика
(одна пишет в базу, другая — в отчёты, третья — в ini), поэтому список «что проверять»
задаёт проверяющий, а не скилл.


> Нарезка батчем F-3 (проход 2, 27.12.2026): принципы, отчёт и грабли перенесены дословно в `references/` (волны 02–03.10.2026 и Закон №7).

## Оглавление (references)
- [audit_essence_ref.md](references/audit_essence_ref.md) — §0–4, 6
- [audit_grabli_wave1_ref.md](references/audit_grabli_wave1_ref.md) — §5, 7–11
- [audit_grabli_wave2_ref.md](references/audit_grabli_wave2_ref.md) — §12–24
- [audit_bridges_ref.md](references/audit_bridges_ref.md) — §25

## 0. СУТЬ АУДИТА ПРОГРАММЫ (три вопроса) (полный §0 — [ref](references/audit_essence_ref.md))
## 1. КАК ИСКАТЬ (своими средствами, не по шаблону) (полный §1 — [ref](references/audit_essence_ref.md))
## 2. ЧТО ПРОВЕРЯТЬ ЖИВЫМ ВЫЗОВОМ (полный §2 — [ref](references/audit_essence_ref.md))
## 3. ТЯЖЁЛОЕ — ПО ФАКТУ, А НЕ ПО СПИСКУ (полный §3 — [ref](references/audit_essence_ref.md))
## 4. МУСОР — СРАЗУ (с честной оговоркой) (полный §4 — [ref](references/audit_essence_ref.md))
## 5. ГРАБЛИ, ПРОВЕРЕННЫЕ НА ЖИЗНИ (02.10.2026, plm_reader) (полный §5 — [ref](references/audit_grabli_wave1_ref.md))
## 6. ОТЧЁТ (полный §6 — [ref](references/audit_grabli_wave1_ref.md))
## 7. НОВЫЕ ГРАБЛИ АУДИТА ПРОГРАММЫ (02.10.2026, orphan_scan) (полный §7 — [ref](references/audit_grabli_wave1_ref.md))
## 8. ГРАБЛИ 02.10.2026, config_audit (вторая нога) (полный §8 — [ref](references/audit_grabli_wave1_ref.md))
## 9. ГРАБЛИ 02.10.2026, copy (служба копирования) (полный §9 — [ref](references/audit_grabli_wave1_ref.md))
## 10. ГЛАВНАЯ ГРАБЛЯ АУДИТА: ИСТОЧНИК ИСТИНЫ (02.10.2026, config_audit, волна 3) (полный §10 — [ref](references/audit_grabli_wave1_ref.md))
## 11. КАК НАХОДИТЬ CREO, КОГДА ОН МЕНЯЕТСЯ ВЕРСИЕЙ (02.10.2026, creo_comb) (полный §11 — [ref](references/audit_grabli_wave1_ref.md))
## 12. ГРАБЛИ 03.10.2026, navigator (поиск → состав → PDF) (полный §12 — [ref](references/audit_grabli_wave2_ref.md))
## 13. АУДИТ УДАЛЯЮЩЕЙ ПРОГРАММЫ: СНАЧАЛА ПЕСОЧИНИЦА (03.10.2026, purge_versions) (полный §13 — [ref](references/audit_grabli_wave2_ref.md))
## 14. КОД ВЫХОДА, НАПИСАННЫЙ «НА ГЛАЗ», МОЖЕТ НЕ РАБОТАТЬ (03.10.2026, log_clean) (полный §14 — [ref](references/audit_grabli_wave2_ref.md))
## 15. ГРАБЛИ 03.10.2026, make_lst (сборка list.lst) (полный §15 — [ref](references/audit_grabli_wave2_ref.md))
## 16. ГРАБЛИ 03.10.2026, copy (повторный аудит, вторая волна) (полный §16 — [ref](references/audit_grabli_wave2_ref.md))
## 17. УНИВЕРСАЛЬНЫЙ ПОИСК CREO: ПЕРЕЕЗД И ОБНОВЛЕНИЕ (03.10.2026, copy/config_audit) (полный §17 — [ref](references/audit_grabli_wave2_ref.md))
## 18. ГРАБЛИ 03.10.2026, dev (аудит папки служебных проверок) (полный §18 — [ref](references/audit_grabli_wave2_ref.md))
## 19. ГРАБЛИ 03.10.2026, log_clean (повторный аудит: защита от занятого файла) (полный §19 — [ref](references/audit_grabli_wave2_ref.md))
## 20. ГРАБЛИ 03.10.2026, dup_scan (двойники по содержимому) (полный §20 — [ref](references/audit_grabli_wave2_ref.md))
## 21. ГРАБЛИ 03.10.2026, ХРАНИЛИЩЕ АГЕНТА (`agent\data\`) (полный §21 — [ref](references/audit_grabli_wave2_ref.md))
## 22. ГРАБЛИ ВТОРОЙ ВОЛНЫ, 03.10.2026 (audit data\, хранилище агента) (полный §22 — [ref](references/audit_grabli_wave2_ref.md))
## 23. ГРАБЛИ ТРЕТЬЕЙ ВОЛНЫ, 03.10.2026 (доделано решение по гиганту) (полный §23 — [ref](references/audit_grabli_wave2_ref.md))
## 24. ГРАБЛИ, ЧЕТВЁРТАЯ ВОЛНА (03.10.2026) (полный §24 — [ref](references/audit_grabli_wave2_ref.md))
## 25. АУДИТ МОСТОВ УПРАВЛЕНИЯ (Закон №7 «Четыре Моста») (полный §25 — [ref](references/audit_bridges_ref.md))
