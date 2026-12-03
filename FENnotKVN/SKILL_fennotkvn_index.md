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
Профиль: `id`, `engine` (ciadpi|winws|winws2), `mode` (user|admin), `priority` (1=первый), `args` (массив CLI-токенов). C01–C05/W01 — фактические, P01–P10 — на разбор.

## 4. Маркеры обновления
- `NEED_ENGINE_UPDATE` — ни один профиль не дал OK контрольному HTTPS → движок устарел; пишется в лог (`config.json` `log_path`).
- `update_core.py` — проверка релизов GitHub API, бэкап перед записью `versions.json`.

## 5. Приёмка
py_compile с workdir, Select-String по маркерам, `tests\test_fennotkvn.py` (4 сценария) — **обязателен после любых правок Windows-модуля**, отчёт в `log\reports\`.

## 6. Живой прогон 03.12.2026 (факты)
- Базовая прямая проба youtube — FAIL; прогон 14:50 (P01–P10): все FAIL → `NEED_ENGINE_UPDATE`.
- ФАКТ 14:56 (v2): ciadpi без --fake/--hosts — C02 (1.2 с), C03 (1.1 с); C01 FAIL — fake не работает.
- ФАКТ: `--out-range`/`--lua-desync` неизвестны `winws.exe` — опции winws2/Lua.
- ФАКТ (протокол): SOCKS5-ответ CONNECT — полный дренаж (иначе `WRONG_VERSION_NUMBER`); TLS `CERT_NONE`, таймаут 5 с.
- ФАКТ: ciadpi — пользовательский SOCKS без raw-сокетов (C02/C03 OK).

## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: winws `--hostlist` — БЕЗ `@`; `-b` у ciadpi по умолчанию 16384; C02 + блок QUIC — OK оба узла за 2.5 с.
- ФАКТ браузер (03.12): **победил W01** (winws + WinDivert + блок QUIC, прозрачный, без системного прокси). C02 (SOCKS5) — только консоль/проверки. `config.json`: active W01, fallback C02.
- `STOP_ALL_NET.bat` — автономный рубильник без Python/ИИ: UAC, taskkill, WinDivert(14), сброс прокси+InternetSetOption(37/39), правило, flushdns, Restart-NetAdapter; `proxy_off.bat` — то же + restore из `proxy_backup.json`.
- `fennotkvn_gui.py` (tkinter): СТАРТ/СТОП/СТОП ВСЁ/Автотест, живой лог, откат `atexit`/`WM_DELETE_WINDOW`; `start_kvn.bat` — `pythonw` без консоли, UAC `Hidden`, отказ → пользовательский режим.
- ФАКТ (браузеры): `ProxyServer = socks=...` читается Chromium как SOCKS4 → ERR_CONNECTION_RESET; решение — PAC `http://127.0.0.1:1081/proxy.pac` → `SOCKS5 :1080`, backup/рубильник держат `AutoConfigURL`.

## 8. Умный автотест (ФАКТ 03.12, нога qwen3.8)
- ФАКТ: `attempt()` — wait 5 с (старт WinDivert), тестит оба узла youtube+i.ytimg; `direct_probe` принимает 200/301/302/404 (404 = достижимость, `HTTPError` ловить отдельно).
- ФАКТ: автотест мягко останавливает движок и **ждёт выхода процесса** (иначе WinDivert занят, probe мерит базовую сеть); crash-retry GUI = 1/1, внешняя остановка движка = один перезапуск.
- ФАКТ: при FAIL — цепочка W01→C02→C03→P01..P04, первый OK → `save_config()` как `active_profile`, GUI переключает выбор.
- ФАКТ портативности: пути относительно `__file__`/`%~dp0`/`%~f0`; лог — `config.json` `log_path` с фолбэком `data\log`; `tests\test_fennotkvn.py` (4 сценария) — после любых правок Windows-модуля.
