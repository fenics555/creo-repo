---
name: plm_network_db_schema_v7
system: CRASH
description: Use when: скан PLM по сетевой базе узла `Z:` падает на `no such column: regen_state` — база по старой схеме v7, код ждёт v12.
when: regen_state, no such column, schema v7, migrate, network db, plm_reader, Z node, scan_to_base
date: 21.12.2026
executor: Kilo
task: PLM_Z_SCHEDULER_AND_PORT_FIX (PLM Reader, узел `Z:\PTC\CREO-START\plm_reader`)
ОШИБКА (дословно, для grep):
scan_to_base ERROR: no such column: regen_state
СИМПТОМ: скан/публикация сетевой базы узла падает при записи в `health`: колонки `regen_state`
в базе нет, хотя код (`SCHEMA_VERSION = 12`, `plm_database.py:70`) её ждёт (бейдж регенерации V248).
ПРИЧИНА: ФАКТ: база узла осталась на схеме v7 (миграции `7→8…11→12` на ней не прогонялись);
сканер по гейту `PLM_ALLOW_NETWORK_DB=1` пишет в сетевую базу и натыкается на отсутствующую колонку.
Повторная грабля: правило `backup_keep: 1` на узле ротировало бэкап `pre_migrate_...` сразу после
публикации — трасса «до миграции» теряется, бэкап надо снимать в урну ДО миграции.
ПРОФИЛАКТИКА:
1. Перед первым сканом по сетевой базе — `python plm_database.py migrate --db <путь базы>` (шаг за
   шагом, бэкап до первого шага); версия хранится в `meta.schema_version`, сверка — `plm_database.py schema`.
2. Скан по сетевой базе — только по явному гейту (`allow_network_db` в настройках узла или
   `PLM_ALLOW_NETWORK_DB=1`), флаг — до записи; тест без выхода на `Z:` — `tests/test_scheduler_v259.py`
   (песочная БД v7 → миграция → запрос `SELECT regen_state FROM health`).
3. Планировщик без дома Агента (узел) использует фолбэк `plm_web_api`; `import sys` в ветках функции
   убран (UnboundLocalError на `sys.path` в `_run_task_impl`).
4. Порт 8767: `ExclusiveHTTPServer` (`SO_EXCLUSIVEADDRUSE`) + проверка занятости при старте — дубль
   процессов (`D:` нога + узел `Z:`) больше не слушает один порт.
ПОВТОРЫ: 1
