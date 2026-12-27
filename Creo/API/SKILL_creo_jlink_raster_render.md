---
name: creo-jlink-raster-render
system: Creo
description: Use when: нужен РАСТР/рендер из Creo через J-Link — PNG/JPEG/TIFF из окна, DPI, альфа, фон, DisplayStyle (Shaded with Edges), скрытие датумов, экспорт чертежа в PDF. Что реально есть в `pfcasync.jar`, а чего нет.
when: рендер, raster, ExportRasterImage, PNG, альфа, DPI, фон, Shaded with Edges, DisplayStyle, display_planes, Model2D, View2D, SheetOwner, PDFExportInstructions, javap, pfcasync.jar
priority: critical
date: 22.12.2026
executor: Kilo
---

# J-Link РЕНДЕР/РАСТР: ВОЗМОЖНОСТИ API И КРАСНЫЕ ЛИНИИ (замер `javap` 22.12.2026)

> Нарезка F-3 (проход 6, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.
## Оглавление (references)
- [jlink_raster_render_redline_and_signatures_ref.md](references/jlink_raster_render_redline_and_signatures_ref.md) — вводная + §1–§2
- [jlink_raster_render_graphical_session_and_pdf_ref.md](references/jlink_raster_render_graphical_session_and_pdf_ref.md) — §3–§7
- [jlink_raster_render_live_run_and_views_ref.md](references/jlink_raster_render_live_run_and_views_ref.md) — §9–§12, ЖИВЫЕ ФАКТЫ 23.12.2026, §8
- [jlink_raster_render_pipeline_and_algorithm_ref.md](references/jlink_raster_render_pipeline_and_algorithm_ref.md) — «АЛГОРИТМ A0-PNG»–«РАЗНЕСЁНКА»

## 1. 🔴 Красная линия: PNG и альфы в J-Link НЕТ (полный §1 — [ref](references/jlink_raster_render_redline_and_signatures_ref.md))
## 2. Сигнатуры рендера (fresh `javap`) (полный §2 — [ref](references/jlink_raster_render_redline_and_signatures_ref.md))
## 3. 🔴 Экспорт растра требует ГРАФИЧЕСКОГО сеанса (полный §3 — [ref](references/jlink_raster_render_graphical_session_and_pdf_ref.md))
## 4. DisplayStyle — только через чертёжный вид (полный §4 — [ref](references/jlink_raster_render_graphical_session_and_pdf_ref.md))
## 5. Датумы: не API, а опции/слои (полный §5 — [ref](references/jlink_raster_render_graphical_session_and_pdf_ref.md))
## 6. Чертежи, листы и PDF без ручной печати (полный §6 — [ref](references/jlink_raster_render_graphical_session_and_pdf_ref.md))
## 7. Правило модуля `creo_render` (утверждено владельцем 22.12.2026) (полный §7 — [ref](references/jlink_raster_render_graphical_session_and_pdf_ref.md))
## 8. Связи (что меняет решение здесь) (полный §8 — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
## 9. ЖИВОЙ ПРОГОН 22.12.2026 — модуль `D:\AI\tools\agent\creo_render` (ФАКТ) (полный §9 — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
## 10. СОХРАНЁННЫЕ ВИДЫ CREO — ЗАМЕР 22.12.2026 (пилот 23-1017GRI) (полный §10 — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
## 11. ЧТО J-LINK ДАЁТ/НЕ ДАЁТ ДЛЯ ПИКСЕЛЬНОГО КАДРА (замер 22.12.2026, справка D:) (полный §11 — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
## 12. РЕГЛАМЕНТ РЕНДЕРОВ (периодический цикл, слово владельца 22.12.2026) (полный §12 — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
### ЖИВЫЕ ФАКТЫ 23.12.2026 (DeepSeek-батл, проверено на ChM-401-001/002) (полный раздел — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
### ЖИВЫЕ ФАКТЫ 23.12.2026 — ЭТАП 1 (артефакт разнесёнки закрыт) (полный раздел — [ref](references/jlink_raster_render_live_run_and_views_ref.md))
## АЛГОРИТМ A0-PNG ДЛЯ КАРТОЧЕК (23.12.2026, слово владельца: описать так, чтобы любая модель повторила) (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
### ИТОГ НАПРАВЛЕНИЯ «РЕНДЕРЫ Creo» (23.12.2026, финал) (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
### API-ГАБАРИТЫ И ОРИЕНТАЦИЯ (23.12.2026, проверено на живых моделях) (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
## РЕГЛАМЕНТ ПАЙПЛАЙНА РЕНДЕРА (слово владельца 24.12.2026 — ОБЯЗАТЕЛЬНО) (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
### ВЫБРАННЫЙ СПОСОБ КРОМОК — ВАРИАНТ 6 (слово владельца 24.12.2026) (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
### РАБОЧАЯ ПАПКА И ТАЙМИНГИ (слово владельца 24.12.2026) (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
### РАЗНЕСЁНКА (jpeg2) — слово владельца 24.12.2026 (полный раздел — [ref](references/jlink_raster_render_pipeline_and_algorithm_ref.md))
