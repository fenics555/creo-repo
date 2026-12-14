name: creo-mfg-post-vericut
system: Creo
description: Use when: постпроцессоры Creo NC (uncx01, G-Post) и связка с VERICUT
when: постпроцессор, uncx01, INTCOM, CL, MCD, vericut, gph, workcell
priority: high

# ПОСТПРОЦЕССОРЫ И VERICUT

1) По Help (`nc\about_nc_post_processing.html`): Creo NC создаёт CL-файлы (ASCII), постпроцессор преобразует их в MCD (управление станком); выбор поста — опция `ncpost_type` (по умолчанию G-Post Austin NC; наш случай — семейство `uncx01` с номерными вариантами `.pNN/.fNN/.sNN` по кодам станков).
2) Структура `uncx01` (ФАКТы аудита `ПРОЗИВОДСТВЕННЫЕ_НАСТРОЙКИ\ПОСТПРОЦЕССОРЫ`): `.pNN` — option-файл (INTCOM: внутренние команды → G/M-коды станка), `.fNN` — формат/REPLACE-секции, `.sNN` — сохранённые состояния; `.tab` — калибровочные таблицы пост-переменных по станку; `.gph` — графика станка в workcell.
3) Известные ручные «костыли» (зафиксированы ФАКТ в `SKILL_CREO_MFG_grabli.md`): `PRINT/ON $$ USE FOR DEVELOPMENT` (листинги в УП), текстовые подстановки циклов `REPLAC G81→G81G98`, `G84→G84G98`, дописывание ADJUST при отсутствии номера смещения (LOADTL), комментарии через `ICODEF(REMARK)`, битая cp866-кодировка заголовков, дубли пост-базы в папках станков.
4) Регламент improvements: один канонический пост с машинными секциями вместо номерных копий; флаги листинга/комментариев — выключены в production; заголовки — UTF-8; сопоставление INTCOM с `.def`-синтаксисом циклов; реестр «станок ↔ пост ↔ .tab».
5) VERICUT: проекты `.vcproject/.vctmp`, библиотека `.tls` (CGTechToolLibrary, APT-геометрия). Связка с Creo NC: инструмент должен приходить из общего реестра (см. tooling_holders), единицы — мм, симуляция по `vcproject` с отчётом; `msgerror.txt` (missing message) — признак отсутствия строк в базе сообщений, не «мелочь».
