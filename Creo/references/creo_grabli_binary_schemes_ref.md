# SKILL_creo_grabli (reference)

> Нарезка F-3 (проход 8, 27.12.2026): main [SKILL_creo_grabli.md](../SKILL_creo_grabli.md) — якоря и TOC-mapping; сюда перенесено дословно (фактически: §130–§157).

## Дословное оглавление (проход 8)

- §130 → [130. 🔴 ДИАПАЗОН `[\xc0-\xff]` ДЛЯ UTF-8-ТЕКСТА ТЕРЯЕТ ВСЮ КИРИЛЛИЦУ (замер 29.10.2026, 89/89)](references/CHRONICLE.md#130-диапазон-xc0-xff-для-utf-8-текста-теряет-всю-кириллицу-замер-29102026-8989)
- §131 → [131. 🔴 `b` — КЛАСС ЗАПИСИ, НЕ КОД ВИДА. СВЕРКА С ЖИВЫМ CREO (замер 29.10.2026)](references/CHRONICLE.md#131-b-класс-записи-не-код-вида-сверка-с-живым-creo-замер-29102026)
- §132 → [132. 🔴 СТАТУС ФИЧЕРА: В ФАЙЛЕ НЕ ЛЕЖИТ — БРАТЬ ОТ CREO (замер 29.10.2026, ЖИВОЙ прогон)](references/CHRONICLE.md#132-статус-фичера-в-файле-не-лежит-брать-от-creo-замер-29102026-живой-прогон)
- §133 → [133. 🔴 `GetNumber()` = null НЕ ЗНАЧИТ «ПОДАВЛЕН» (замер 29.10.2026, живой Creo)](references/CHRONICLE.md#133-getnumber-null-не-значит-подавлен-замер-29102026-живой-creo)
- §134 → [134. 🔴 `XToolkitAmbiguous` — ЭТО ДВА CREO, А НЕ «CREO НЕ НАЙДЕН» (замер 29.10.2026)](references/CHRONICLE.md#134-xtoolkitambiguous-это-два-creo-а-не-creo-не-найден-замер-29102026)
- §134.1 → [134.1 🔴 C API ДАЁТ СВЯЗИ, КОТОРЫХ НЕ ДАЁТ J-LINK (первоисточник, 29.10.2026)](references/CHRONICLE.md#1341-c-api-даёт-связи-которых-не-даёт-j-link-первоисточник-29102026)
- §137 → [137. 🔴 МАШИННЫЕ ДАННЫЕ ЧПУ В ФАЙЛЕ (важнее ручной карточки) — замер 29.10.2026](references/CHRONICLE.md#137-машинные-данные-чпу-в-файле-важнее-ручной-карточки-замер-29102026)
- §138 → [138. 🏆 КАРТА ПОЛЕЙ ЛЕЖИТ В САМОМ ФАЙЛЕ — Creo пишет САМООПИСАНИЕ (замер 29.10.2026, фаза 15)](references/CHRONICLE.md#138-карта-полей-лежит-в-самом-файле-creo-пишет-самоописание-замер-29102026-фаза-15)
- §140 → [140. 🏆 ПОЛЕ `type` И `parent` — КАРТА БЛОКА ФИЧЕРА РАЗОБРАНА (замер 29.10.2026, фаза 16)](references/CHRONICLE.md#140-поле-type-и-parent-карта-блока-фичера-разобрана-замер-29102026-фаза-16)
- §141 → [141. 🏆 `MACHINING_TIME` ЧИТАЕТСЯ ИЗ ФАЙЛА — 10 из 10 (замер 29.10.2026, фаза 16)](references/CHRONICLE.md#141-machiningtime-читается-из-файла-10-из-10-замер-29102026-фаза-16)
- §142 → [142. 🚫 `cadmpeg` ДЛЯ CREO БЕСПОЛЕЗЕН (проверено 29.10.2026, фаза 11)](references/CHRONICLE.md#142-cadmpeg-для-creo-бесполезен-проверено-29102026-фаза-11)
- §143 → [143. 🔴 ИСПРАВЛЕНИЕ §128: `b` = ЗНАЧЕНИЕ ПАРАМЕТРА, А НЕ «СЪЕДЕННЫЙ БАЙТ» (29.10.2026, фаза 17)](references/CHRONICLE.md#143-исправление-128-b-значение-параметра-а-не-съеденный-байт-29102026-фаза-17)
- §145 → [145. 🏆🏆 КОРНЕВАЯ КАРТА ВСЕГО ФАЙЛА — `#UGC_TOC` (29.10.2026, фаза 20) — ГЛАВНОЕ ОТКРЫТИЕ](references/CHRONICLE.md#145-корневая-карта-всего-файла-ugctoc-29102026-фаза-20-главное-открытие)
- §147 → [147. 🔴🔴 ЗАКОН МЕТОДА: ЧИТАТЬ ФАЙЛ **ТОЛЬКО ЧЕРЕЗ `#UGC_TOC`** — ЭТО ВЕРХНЯЯ КАРТА (29.10.2026, фаза 21)](references/CHRONICLE.md#147-закон-метода-читать-файл-только-через-ugctoc-это-верхняя-карта-29102026-фаза-21)
- §149 → [149. 🏆🏆 ТИП ФАЙЛА — В ЗАГОЛОВКЕ `#UGC:2`, НЕ В РАСШИРЕНИИ (29.10.2026, фаза 23)](references/CHRONICLE.md#149-тип-файла-в-заголовке-ugc2-не-в-расширении-29102026-фаза-23)
- §150 → [150. 🏆🏆🏆 СВЯЗИ РАСКРЫТЫ — `FeatDefs*` + `IdsGen*` + `ModelView` (29.10.2026, фаза 24)](references/CHRONICLE.md#150-связи-раскрыты-featdefs-idsgen-modelview-29102026-фаза-24)
- §151 → [151. 📋 СЕКЦИИ PART (деталь) — ПОЛНЫЙ TOC (замер 29.10.2026, ИСПРАВЛЕНО фазой 25)](references/CHRONICLE.md#151-секции-part-деталь-полный-toc-замер-29102026-исправлено-фазой-25)
- §152 → [152. 🏆🏆🏆 СВЯЗИ И СТАТУС — В `AllFeatur`! (29.10.2026, фаза 25) — C API НЕ НУЖЕН](references/CHRONICLE.md#152-связи-и-статус-в-allfeatur-29102026-фаза-25-c-api-не-нужен)
- §153 → [153. 🏆🏆🏆 `feat_defs_<N>` = ТИПЫ ЭЛЕМЕНТОВ, `feattype_key` = ОПИСАНИЕ (29.10.2026, фаза 25)](references/CHRONICLE.md#153-featdefsn-типы-элементов-feattypekey-описание-29102026-фаза-25)
- §154 → [154. 🏆🏆🏆 КОДЫ ТИПОВ ЭЛЕМЕНТОВ НАЙДЕНЫ — `feat_defs_<N>` СТАБИЛЬНЫ (29.10.2026, фаза 26)](references/CHRONICLE.md#154-коды-типов-элементов-найдены-featdefsn-стабильны-29102026-фаза-26)
- §155 → [155. 🏆🏆🏆 ФОРМАТ ЧИСЕЛ РАЗГАДАН — `F8 <len> <байты>` / `F4` / `F1` (29.10.2026, фаза 26)](references/CHRONICLE.md#155-формат-чисел-разгадан-f8-len-байты-f4-f1-29102026-фаза-26)
- §156 → [156. 🏆🏆🏆 СЛОВАРЬ ТИПОВ СОШЁЛСЯ: `feat_defs_<N>` = `pfcFEATTYPE` **+ 910** (29.10.2026, фаза 27)](references/CHRONICLE.md#156-словарь-типов-сошёлся-featdefsn-pfcfeattype-910-29102026-фаза-27)
- §157 → [157. 🏆🏆🏆 РАЗГРАНИЧЕНИЕ: `911…1031` = ТИПЫ, `1232+` = `id` ЗАПИСИ (29.10.2026, фаза 28)](references/CHRONICLE.md#157-разграничение-9111031-типы-1232-id-записи-29102026-фаза-28)

## Дословные указатели (проход 8)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)

> Полное содержимое → [references/CHRONICLE.md](references/CHRONICLE.md)
