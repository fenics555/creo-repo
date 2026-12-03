---
name: fennotkvn-index
system: FENnotKVN
description: Use when: DPI-обход FENnotKVN — архитектура 3 ОС, выбор движка (winws/WinDivert vs ciadpi), формат strategies.json, автоперебор стратегий, маркеры обновления.
when: FENnotKVN, DPI, zapret, byedpi, ciadpi, winws, WinDivert, strategies.json, NEED_ENGINE_UPDATE, обход блокировок, SOCKS5 1080
priority: high
date: 03.12.2026
executor: Kilo
---
# FENnotKVN — карта направления

> Ссылки на закон, не пересказ (`.clinerules` §0). Разведка — `SKILL_recon.md`; правка — `SKILL_edit_gotchas.md` §0; адреса — `CORE\CULTURE_files.md`.

## 1. Домен
Инженерный инструмент обхода DPI под управлением ИИ. Три ОС-ветки: `D:\AI\tools\FENnotKVN\windows\`, `android\`, `ios\`; общий список списков хостов `shared\lists\`, настройки `settings\`.

## 2. Два движка — выбор по правам (нюансы, 03.12.2026)
- **winws / winws2 (zapret-win-bundle)**: перехват через драйвер WinDivert64.sys → **админ-права обязательны** (`elevator.exe`; `sc stop windivert` — от администратора). Подписанный драйвер; Win8+ x64 — «may require to disable secure boot», ARM64 — «requires testsigning mode». Античиты/антивирусы — «классы повышенного риска» (readme L47,53). Скрытность: `windivert-hide` (служба/файл → Monkey/Monkey64.sys) работает только против проверок по имени службы/файла, не по имени устройства.
- **ciadpi (hufrea/byedpi)**: «The program is a local SOCKS proxy server» :1080 — пользовательский уровень, админ не нужен. Windows-дельта: нет `-D/--daemon`, `-F/--tfo`, `-S/--md5sig`, `-Y/--drop-sack`; `--fake` нестабилен; disorder-ретрансмиссия начинается с максимального ACK → оптимум `--split 1+s --disorder 3+s` и `--disorder 1 --fake -1`.
- **Правило прототипа**: перебор начинается с ciadpi (без прав), WinDivert — второй эшелон.

## 3. Формат strategies.json
Профиль: `id`, `engine` (ciadpi|winws2), `mode` (user|admin), `priority` (1=первый), `args` (массив CLI-токенов, точные цитаты из `D:\AI\log\reports\FENNOTKVN_RECON.md`). Профили P01–P10: P06–P10 — ciadpi, P01–P05 — winws2.

## 4. Маркеры обновления
- `NEED_ENGINE_UPDATE` — ни один профиль не дал OK контрольному HTTPS-ресурсу → движок устарел/нужны новые стратегии; пишется в `D:\AI\log\FENnotKVN\FENnotKVN.log`.
- `update_core.py` — проверка релизов bol-van/zapret-win-bundle и hufrea/byedpi (GitHub API), перед записью `versions.json` — бэкап `data\backup\pre_<метка>_versions.json` (`SKILL_edit_gotchas.md` §0).

## 5. Приёмка
py_compile через `run_commands` с workdir окна инструмента, Select-String по маркерам, отчёт в `D:\AI\log\reports\`.

## 6. Живой прогон 03.12.2026 (факты)
- Базовый прямой пробы youtube.com — FAIL (DPI блокирует); прогон 14:50 (P01–P10): ни один не работал → `NEED_ENGINE_UPDATE`.
- ФАКТ прогон 14:56 (стратегическая правка v2): **работают ciadpi без --fake/--hosts** — C02 `--disorder 1+s --tlsrec 1+s` (OK, 1.2 с) и C03 `--split 2 --disorder 1 --tlsrec 1+s` (OK, 1.1 с); C01 FAIL — работают фрагментации ClientHello, не fake-подмена.
- ФАКТ: `--out-range`/`--lua-desync` неизвестны `winws.exe` (help: «unknown option -- out-range=-d10») — опции winws2/Lua. P03 упал на hostlist (cygwin не открыл `@files/...`).
- ФАКТ (протокол): SOCKS5-ответ CONNECT = 10 байт; читать только 4 нельзя — остатки портят TLS-поток (`WRONG_VERSION_NUMBER`). Полный дренаж — в `socks5_probe`. TLS-контекст пробы — `CERT_NONE`. Таймаут 5 с, `terminate()` в `finally`.
- ПРЕДПОЛОЖЕНИЕ: ciadpi на Windows не десинхронит без raw-сокетов (README: «--fake нестабилен») — быстрый FAIL P07 (1.1 с) = ответ DPI, не баг probe.
- Для рабочего профиля нужен: winws2 с WinDivert от администратора (профили P01–P05 прогонялись при admin=True — FAIL, требуется разбор фильтра/Lua) или DPI-специфичные стратегии — следующий этап.
