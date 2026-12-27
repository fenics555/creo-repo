---
name: creo_creoson_sessions_workdirs
system: Creo
description: Use when: старт Creo и CREOSON, сессии (сколько их, какую открыл, как переключаться), рабочие директории, поиск файлов/сборок/деталей/чертежей
when: сессия, session, connect, disconnect, старт Creo, start_creo, рабочий каталог, cd, pwd, list_files, list_dirs, рабочие директории
priority: critical
---
# CREOSON: СЕССИИ, СТАРТ И РАБОЧИЕ ДИРЕКТОРИИ (живые пробы 17.09.2026)

> Нарезка F-3 (проход 10, 27.12.2026): весь текст перенесён дословно в `references/`; здесь — оглавление и якоря разделов.

## Оглавление (references)
- [1. СЕССИИ: что такое sessionId](#1-сессии-что-такое-sessionid) — §1–§2 ([ref](references/creo_creoson_sessions_and_start_ref.md))
- [2. СТАРТ/СТОП Creo через CREOSON](#2-стартстоп-creo-через-creoson) — §1–§2 ([ref](references/creo_creoson_sessions_and_start_ref.md))
- [3. РАБОЧИЕ ДИРЕКТОРИИ (работа идёт ТОЛЬКО через них)](#3-рабочие-директории-работа-идёт-только-через-них) — §3–§5 ([ref](references/creo_creoson_workdirs_and_search_ref.md))
- [4. ПОИСК ФАЙЛОВ / СБОРОК / ДЕТАЛЕЙ / ЧЕРТЕЖЕЙ](#4-поиск-файлов--сборок--деталей--чертежей) — §3–§5 ([ref](references/creo_creoson_workdirs_and_search_ref.md))
- [5. ТО ЖЕ ЧЕРЕЗ РОДНОЕ API (Creo.JS) — для сверки](#5-то-же-через-родное-api-creojs--для-сверки) — §3–§5 ([ref](references/creo_creoson_workdirs_and_search_ref.md))
- [6. ЖИВЫЕ ПРОБЫ УПРАВЛЕНИЯ CREO (17.09.2026)](#6-живые-пробы-управления-creo-17092026) — §6–§7 ([ref](references/creo_creoson_live_probes_ref.md))
- [7. ДВЕ СЕССИИ И ЧУЖАЯ РАБОЧАЯ ПАПКА — горький урок 17.09.2026](#7-две-сессии-и-чужая-рабочая-папка--горький-урок-17092026) — §6–§7 ([ref](references/creo_creoson_live_probes_ref.md))
- [8. ЧТО kill_creo ДЕЛАЕТ С JVM И КАК УБИВАТЬ НУЖНЫЙ ИНСТАНС (18.09.2026)](#8-что-kill_creo-делает-с-jvm-и-как-убивать-нужный-инстанс-18092026) — §8–§10 ([ref](references/creo_creoson_kill_creo_and_jvm_ref.md))
- [9. ЭКСПЕРИМЕНТ «НЕСКОЛЬКО CREO — УБИТЬ ТОЛЬКО НУЖНЫЙ» (19.09.2026)](#9-эксперимент-«несколько-creo--убить-только-нужный»-19092026) — §8–§10 ([ref](references/creo_creoson_kill_creo_and_jvm_ref.md))
- [10. ВТОРОЙ CREOSON ПРИ ДВУХ CREO — ОТКАЗ И ПАДЕНИЕ JVM (22.09.2026)](#10-второй-creoson-при-двух-creo--отказ-и-падение-jvm-22092026) — §8–§10 ([ref](references/creo_creoson_kill_creo_and_jvm_ref.md))

## 1. СЕССИИ: что такое sessionId
полный §1–§2 — [ref](references/creo_creoson_sessions_and_start_ref.md)

## 2. СТАРТ/СТОП Creo через CREOSON
полный §1–§2 — [ref](references/creo_creoson_sessions_and_start_ref.md)

## 3. РАБОЧИЕ ДИРЕКТОРИИ (работа идёт ТОЛЬКО через них)
полный §3–§5 — [ref](references/creo_creoson_workdirs_and_search_ref.md)

## 4. ПОИСК ФАЙЛОВ / СБОРОК / ДЕТАЛЕЙ / ЧЕРТЕЖЕЙ
полный §3–§5 — [ref](references/creo_creoson_workdirs_and_search_ref.md)

## 5. ТО ЖЕ ЧЕРЕЗ РОДНОЕ API (Creo.JS) — для сверки
полный §3–§5 — [ref](references/creo_creoson_workdirs_and_search_ref.md)

## 6. ЖИВЫЕ ПРОБЫ УПРАВЛЕНИЯ CREO (17.09.2026)
полный §6–§7 — [ref](references/creo_creoson_live_probes_ref.md)

## 7. ДВЕ СЕССИИ И ЧУЖАЯ РАБОЧАЯ ПАПКА — горький урок 17.09.2026
полный §6–§7 — [ref](references/creo_creoson_live_probes_ref.md)

## 8. ЧТО kill_creo ДЕЛАЕТ С JVM И КАК УБИВАТЬ НУЖНЫЙ ИНСТАНС (18.09.2026)
полный §8–§10 — [ref](references/creo_creoson_kill_creo_and_jvm_ref.md)

## 9. ЭКСПЕРИМЕНТ «НЕСКОЛЬКО CREO — УБИТЬ ТОЛЬКО НУЖНЫЙ» (19.09.2026)
полный §8–§10 — [ref](references/creo_creoson_kill_creo_and_jvm_ref.md)

## 10. ВТОРОЙ CREOSON ПРИ ДВУХ CREO — ОТКАЗ И ПАДЕНИЕ JVM (22.09.2026)
полный §8–§10 — [ref](references/creo_creoson_kill_creo_and_jvm_ref.md)
