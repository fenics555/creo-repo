---
name: powershell_plm_reader_sync
system: Команды
description: Use when: PLM Reader и шара Z: — КТО имеет право трогать шару (закон владельца 14.10.2026)
when: plm_reader, шара, Z:, CREO-START, sync_to_share, sync_check, синхронизация на шару, обновление шары, копия на шаре, PTС
date: 13.11.2026
priority: critical
executor: Cline
---

# PLM Reader: ПРАВИЛО ШАРЫ (закон владельца, 14.10.2026)

**Шара `Z:\PTC\CREO-START\plm_reader` агентами НЕ трогается ни в каком виде** — не синхронизируется,
не откатывается, не правится. Её обновляет **ТОЛЬКО ВЛАДЕЛЕЦ САМ РУКАМИ** и лично проверяет
механизм обновления (кнопка «Проверить обновления»; свежесть канала — GitHub `version.json` → релиз).

- Агент правит **только D:** (`D:\AI\tools\plm_reader` — рабочая версия, git `fenics555/plm_reader`).
- **`sync_to_share.ps1` / `sync_check.ps1` агенту запускать ЗАПРЕЩЕНО** — это инструменты владельца.
  Исключение — прямое слово владельца в тексте задачи («запусти sync_to_share»).
- Релиз агента: `APP_VERSION` → `python make_version_json.py "<notes>"` → адресный git push
  с `version.json` (git — по `CORE\SKILL_core_parallel_legs.md`). На этом **СТОП** — шага
  «синхронизация на шару» в релизе **НЕТ**.
- Приёмка: `python _smoke_v87.py` → последняя строка `SMOKE OK`.
- Живой инцидент 14.10.2026: V88 уехала на шару ручным запуском `sync_to_share` «по регламенту»
  из эстафеты — владелец это запретил; регламент (README) и этот скилл исправлены.
