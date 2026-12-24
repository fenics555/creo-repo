name: creo-mfg-index
system: Creo
description: Use when: подраздел MFG темы Creo — указатель на скиллы по Manufacturing (NC/ЧПУ)
when: creo, mfg, nc, чпу, постпроцессор, режимы резания, VERICUT
priority: medium

# ПОДРАЗДЕЛ MFG (темa Creo Manufacturing / NC)
Вход темы — главный индекс: `..\SKILL_creo_index.md`.
Источник знаний: русский Help Creo 13 `D:\PTC\CREO13\Creo 13.4.1.0\creo_help_pma\russian\manufacturing\` (READ-ONLY) + аудит `Z:\PTC\CREO-START\НАСТРОЙКИ\ПРОЗИВОДСТВЕННЫЕ_НАСТРОЙКИ` (отчёты `D:\AI\tmp\log\reports\REPORT_cutting_modes_analysis_2026-12-14.md`, `REPORT_creo_mfg_help_2026-12-14.md`).

Скиллы:
- `SKILL_CREO_MFG_feeds_speeds.md` — штатный авторасчёт режимов (Vc/fz/z → n/F), параметры `TOOL_ROUGH/FINISH_*`
- `SKILL_CREO_MFG_relations_templates.md` —Relations в NC, выражения параметров, шаблоны, Process Table
- `SKILL_CREO_MFG_tooling_holders.md` — библиотека инструмента, `.tpm`, 3D-модели, оправки/патроны, VERICUT-библиотека
- `SKILL_CREO_MFG_post_vericut.md` — постпроцессоры (`uncx01`, `ncpost_type`, INTCOM) и связка с VERICUT
- `SKILL_CREO_MFG_grabli.md` — грабли нашей папки ПРОЗИВОДСТВЕННЫЕ_НАСТРОЙКИ
