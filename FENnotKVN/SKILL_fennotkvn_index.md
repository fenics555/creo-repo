---
name: fennotkvn-index
system: FENnotKVN
description: Use when: DPI-обход FENnotKVN — 3 ОС, выбор движка, strategies.json, GUI/рубель.
when: FENnotKVN, DPI, zapret, byedpi, ciadpi, winws, WinDivert, strategies.json, NEED_ENGINE_UPDATE, автотест, SOCKS5 1080
priority: high
date: 03.12.2026
executor: Kilo
---
# FENnotKVN — карта направления

> Ссылки на закон, не пересказ (`.clinerules` §0). Разведка — `SKILL_recon.md`; правка — `SKILL_edit_gotchas.md` §0.

## 1. Домен
Инструмент обхода DPI. Три ОС-ветки: `windows\`, `android\`, `ios\`; списки `shared\lists\`, настройки `settings\`.

## 2. Два движка — выбор по правам (нюансы, 03.12.2026)
- **winws / winws2 (zapret-win-bundle)**: WinDivert64.sys → **админ-права обязательны**.
- **ciadpi (hufrea/byedpi)**: SOCKS :1080, пользовательский уровень. Windows-дельта: нет `-D/-F/-S/-Y`; `--fake` нестабилен.
- **Правило прототипа**: перебор — сначала ciadpi (без прав), WinDivert второй эшелон.

## 3. Формат strategies.json
Профиль: `id`, `engine` (ciadpi|winws|winws2), `mode`, `priority` (1=первый), `args`. C01–C05/W01 — фактические.

## 4. Маркеры обновления
- `NEED_ENGINE_UPDATE` — ни один профиль не дал OK контрольному HTTPS → движок устарел; пишется в лог (`config.json` `log_path`).
- `update_core.py` — проверка релизов GitHub API, бэкап перед записью `versions.json`.

## 5. Приёмка
py_compile с workdir, Select-String по маркерам, `tests\test_fennotkvn.py` — **обязателен после правок Windows-модуля**; отчёт в `log\reports\`.

## 6. Живой прогон 03.12.2026 (факты)
- База youtube FAIL; прогон P01–P10 — все FAIL → `NEED_ENGINE_UPDATE`.
- ФАКТ 14:56 (v2): ciadpi без --fake/--hosts — C02 (1.2 с), C03 (1.1 с); C01 FAIL — fake не работает.
- ФАКТ: `--out-range`/`--lua-desync` неизвестны `winws.exe` — опции winws2/Lua.
- ФАКТ (протокол): SOCKS5-ответ CONNECT — полный дренаж (иначе `WRONG_VERSION_NUMBER`); TLS `CERT_NONE`, таймаут 5 с.
- ФАКТ: ciadpi — пользовательский SOCKS без raw-сокетов (C02/C03 OK).

## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: winws `--hostlist` — БЕЗ `@`; `-b` у ciadpi по умолчанию 16384; C02 + блок QUIC — OK оба узла за 2.5 с.
- ФАКТ браузер (03.12): **победил W01** (winws + WinDivert + блок QUIC, прозрачный). C02 — резерв; active W01, fallback C02.
- `STOP_ALL_NET.bat` — рубильник (UAC, taskkill, WinDivert(14), сброс прокси, flushdns); `proxy_off.bat` — restore.
- `fennotkvn_gui.py` (tkinter): СТАРТ/СТОП/Автотест, откат `atexit`; `start_kvn.bat` — `pythonw`, отказ UAC → пользовательский режим.
- ФАКТ (браузеры): `socks=` читается Chromium как SOCKS4 (ERR_CONNECTION_RESET) — решение PAC `127.0.0.1:1081/proxy.pac` → SOCKS5.

## 8. Умный автотест (ФАКТ 03.12, нога qwen3.8)
- ФАКТ `attempt()`: ciadpi wait 5 с; winws прогрев 1.5 с + retry 2 (без прогрева — ложный FAIL); узлы youtube+i.ytimg; `direct_probe`: 404 = достижимость.
- ФАКТ: автотест ждёт выхода процесса перед probe (WinDivert-хендл); crash-retry GUI = 1/1.
- ФАКТ `build_order` (admin): W01→P01..P05, C02 — резерв; первый OK → `active_profile`; при winws PAC форс-OFF.
- ФАКТ портативности: пути `__file__`/`%~dp0`; `tests\test_fennotkvn.py` обязателен после правок Windows-модуля (03.12 17:01 — 16/16 PASS). Правка — с бэкапом `pre_`.

## 9. Android-контур (03.12, этап 2)
- Корень `android\`: CMake `byedpi/*.c` (минус `win_service.c`) + ndk-build `jni\Android.mk` → `hev-socks5-tunnel` (клон heiher, submodule init); `cpp\byedpi` — pinned commit `078842` (v0.13).
- `assets\strategies.json` — только ciadpi, C02/C03 первыми. Kotlin `byedpi\strategy\` (маркер `// fennotkvn`): StrategyRepository (org.json), StrategyTester (probe i.ytimg, 404=дост.), StrategyAutoSelector (`byedpi_cmd_args`, ServiceManager, ключ `active_strategy`), кнопка `strategy_check_button`. Gradle — по слову владельца.
- Грабли: Gradle 8.4 требует JDK ≤21 (`tools\jdk17`) — на JBR 25 падает Kotlin-DSL; C-обвязка совместима с byedpi **v0.13 (078842)**, не с v0.17.3.
