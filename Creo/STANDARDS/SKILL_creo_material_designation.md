---
name: creo-material-designation
system: Creo
description: КАК ЗАПИСЫВАТЬ МАТЕРИАЛ В ЧЕРТЁЖ (ЕСКД ГОСТ 2.109-2023 + 2.104) + ПОЧЕМУ КАРТОЧКА .mtl НЕ ЧИТАЕТСЯ (правила PTC из справки creo_help_pma: знаки напряжений, диапазон Пуассона, лимит 31 символ). Проверено по живым шаблонам Z:\PTC\CREO-START\НАСТРОЙКИ\ФОРМАТЫ\a4.frm.1 и по справке Creo 12.4.2.0
when: МАТЕРИАЛ в чертёж, основная надпись, ЕСКД материал, графа 3, обозначение материала, PTC_MATERIAL_DESCRIPTION, material.param, шаблон чертежа, материал не читается, материал не виден, карточка не читается, правила PTC, TENSILE_ULTIMATE_STRESS, POISSON_RATIO, reserved_matl_param
priority: high
date: 06.11.2026
executor: Cline
---

# МАТЕРИАЛ В ЧЕРТЁЖ: ПОЛЯ, ФОРМАТ, ТИПЫ (ЕСКД)

> Нарезка батчем F-3 (проход 3, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.
## Оглавление (references)
- [material_designation_eskd_and_fields_ref.md](references/material_designation_eskd_and_fields_ref.md) — §1–§4
- [material_designation_grabli_ref.md](references/material_designation_grabli_ref.md) — §6 (§6.1–6.8)
- [material_designation_restoration_and_config_ref.md](references/material_designation_restoration_and_config_ref.md) — §7–§14
- [material_designation_gost_shtrikhovka_ref.md](references/material_designation_gost_shtrikhovka_ref.md) — §18, §17

## 1. 🔴 ТЕКУЩЕЕ СОСТОЯНИЕ (живая находка в шаблоне) (полный §1 — [ref](references/material_designation_eskd_and_fields_ref.md))
## 2. КОГДА ТИП МАТЕРИАЛА ВЫВОДИТЬ, А КОГДА НЕТ (ЕСКД 2.109 / 2.104) (полный §2 — [ref](references/material_designation_eskd_and_fields_ref.md))
## 3. СМЫСЛ ПОЛЕЙ (карта) (полный §3 — [ref](references/material_designation_eskd_and_fields_ref.md))
## 4. ИМЕНА (Name) — по живой проверке (полный §4 — [ref](references/material_designation_eskd_and_fields_ref.md))
## 6. 🔴 ГРАБЛИ ЭТОЙ ТЕМЫ (живые, 05.11.2026) (полный §6 — [ref](references/material_designation_grabli_ref.md))
### 6.1. ДВА ПАРАМЕТРА-ДВОЙНИКА: `МАТЕРИАЛ` и `Материал` (полный §6.1 — [ref](references/material_designation_grabli_ref.md))
### 6.2. 🔴 PowerShell: `-eq` НЕ РАЗЛИЧАЕТ РЕГИСТР! (полный §6.2 — [ref](references/material_designation_grabli_ref.md))
### 6.3. Поля-двойники у материала (карта) (полный §6.3 — [ref](references/material_designation_grabli_ref.md))
### 6.4. Regex `Name\s*=\s*МАТЕРИАЛ\s*$` ловит `МАТЕРИАЛ_МАРКА` (полный §6.4 — [ref](references/material_designation_grabli_ref.md))
### 6.5. 🔴 ПОДПИСЬ ЕДИНИЦЫ ВРЁТ — ВЕРИТЬ ЧИСЛУ И ФИЗИКЕ (06.11.2026) (полный §6.5 — [ref](references/material_designation_grabli_ref.md))
### 6.6. 🔴 ЭТАЛОН ЕДИНИЦ (unit_mgr.inf, живой скрин владельца) (полный §6.6 — [ref](references/material_designation_grabli_ref.md))
### 6.7. 🔴 Creo УМЕЕТ ПЕРЕВОДИТЬ ЕДИНИЦЫ, НО ЛУЧШЕ ПРИВОДИТЬ (уточнение владельца) (полный §6.7 — [ref](references/material_designation_grabli_ref.md))
### 6.8. 🔴 БИНАРНЫЕ ФАЙЛЫ Creo НЕ ПРАВИТЬ ТЕКСТОМ (полный §6.8 — [ref](references/material_designation_grabli_ref.md))
## 7. СВЯЗАННЫЕ (полный §7 — [ref](references/material_designation_restoration_and_config_ref.md))
## 8. 🔴 ГРАБЛИ ВОССТАНОВЛЕНИЯ (06.11.2026, 2501 файл) (полный §8 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.1. `Type = Real` — значение БЕЗ КАВЫЧЕК (полный §8.1 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.2. БЛОК `МАТЕРИАЛ_МАРКА` МОЖЕТ БЫТЬ РАЗОРВАН (полный §8.2 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.3. ЗАПЯТАЯ ПОСЛЕ `}` ОБЯЗАТЕЛЬНА (полный §8.3 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.4. ГОСТ 380-2005 — ТОЛЬКО ДЛЯ СТАЛИ ОБЫКНОВЕННОГО КАЧЕСТВА (полный §8.4 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.5. ПОДПИСЬ ЕДИНИЦЫ ВРЁТ — ВЕРИТЬ ЧИСЛУ И ФИЗИКЕ (полный §8.5 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.6. ДВА ПАРАМЕТРА-ДВОЙНИКА `МАТЕРИАЛ` / `Материал` (полный §8.6 — [ref](references/material_designation_restoration_and_config_ref.md))
### 8.7. ПРАВИЛО МАРКИ (извлечение из МАТЕРИАЛ) (полный §8.7 — [ref](references/material_designation_restoration_and_config_ref.md))
## 9. 🔴 ЭТАЛОН ЕДИНИЦ ммКС + ТАБЛИЦА ПЕРЕСЧЁТА (06.11.2026) (полный §9 — [ref](references/material_designation_restoration_and_config_ref.md))
## 10. ТАБЛИЦЫ ГИБКИ (`bend_tables`) (полный §10 — [ref](references/material_designation_restoration_and_config_ref.md))
## 11. СОЗДАНИЕ НОВОГО МАТЕРИАЛА (полный §11 — [ref](references/material_designation_restoration_and_config_ref.md))
## 12. 🔴🔴 ПОЧЕМУ КАРТОЧКА НЕ ЧИТАЕТСЯ — ПРАВИЛА PTC (06.11.2026) (полный §12 — [ref](references/material_designation_restoration_and_config_ref.md))
## 13. ШТРИХОВКА В ЧЕРТЕЖЕ: ЭТАЛОН И ПРАВИЛА (06.11.2026) (полный §13 — [ref](references/material_designation_restoration_and_config_ref.md))
## 14. ОПЦИИ config.pro ПО МАТЕРИАЛАМ И ШТРИХОВКЕ (PDF-первоисточник, 06.11.2026) (полный §14 — [ref](references/material_designation_restoration_and_config_ref.md))
### 14.1. ОПЦИИ МАТЕРИАЛОВ (дословно из PDF) (полный §14.1 — [ref](references/material_designation_restoration_and_config_ref.md))
### 14.2. ОПЦИИ ШТРИХОВКИ (весь перечень из 384 страниц) (полный §14.2 — [ref](references/material_designation_restoration_and_config_ref.md))
### 14.3. ПРОЧИЕ ОПЦИИ ПО МАТЕРИАЛАМ (полный §14.3 — [ref](references/material_designation_restoration_and_config_ref.md))
## 18. 🟢 ДОЛГИ ЗАКРЫТЫ: РАССИНХРОН ПОЛЕЙ В КАРТОЧКАХ (10–11.11.2026) (полный §18 — [ref](references/material_designation_gost_shtrikhovka_ref.md))
## 17. 🟢 ГОСТ-ШТРИХОВКИ ПРИВЯЗАНЫ К МАТЕРИАЛАМ (06.11.2026) (полный §17 — [ref](references/material_designation_gost_shtrikhovka_ref.md))
