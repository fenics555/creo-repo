---
name: fennotkvn-index
system: FENnotKVN
description: Use when: DPI-обход FENnotKVN — архитектура 3 ОС, выбор движка, формат strategies.json, GUI/рубель.
when: FENnotKVN, DPI, zapret, byedpi, ciadpi, winws, WinDivert, strategies.json, NEED_ENGINE_UPDATE, обход блокировок, SOCKS5 1080
priority: high
date: 03.12.2026
executor: Kilo
---
# FENnotKVN — карта направления

> Ссылки на закон, не пересказ (`.clinerules` §0). Разведка — `SKILL_recon.md`; правка — `SKILL_edit_gotchas.md` §0.

## 1. Домен
Инженерный инструмент обхода DPI под управлением ИИ. Три ОС-ветки: `windows\`, `android\`, `ios\`; общие списки `shared\lists\`, настройки `settings\`.

## 2. Два движка — выбор по правам (нюансы, 03.12.2026)
- **winws / winws2 (zapret-win-bundle)**: перехват через WinDivert64.sys → **админ-права обязательны**; Win8+ x64 — может требовать отключённый secure boot; `windivert-hide` — только против проверок по имени службы/файла.
- **ciadpi (hufrea/byedpi)**: local SOCKS proxy :1080, пользовательский уровень. Windows-дельта: нет `-D/-F/-S/-Y`; `--fake` нестабилен; оптимум `--split 1+s --disorder 3+s`.
- **Правило прототипа**: перебор — сначала ciadpi (без прав), WinDivert второй эшелон.

## 3. Формат strategies.json
Профиль: `id`, `engine` (ciadpi|winws|winws2), `mode` (user|admin), `priority` (1=первый), `args` (массив CLI-токенов). C01–C05/W01 — фактические, P01–P10 — на разбор.

## 4. Маркеры обновления
- `NEED_ENGINE_UPDATE` — ни один профиль не дал OK контрольному HTTPS-ресурсу → движок устарел/нужны новые стратегии; пишется в `D:\AI\log\FENnotKVN\FENnotKVN.log`.
- `update_core.py` — проверка релизов zapret-win-bundle и hufrea/byedpi (GitHub API), бэкап перед записью `versions.json` (`SKILL_edit_gotchas.md` §0).

## 5. Приёмка
py_compile с workdir, Select-String по маркерам, отчёт в `log\reports\`.

## 6. Живой прогон 03.12.2026 (факты)
- Базовая прямая проба youtube.com — FAIL; прогон 14:50 (P01–P10): все FAIL → `NEED_ENGINE_UPDATE`.
- ФАКТ прогон 14:56 (v2): **работают ciadpi без --fake/--hosts** — C02 `1+s`/`1+s` (1.2 с), C03 `split 2/disorder 1/tlsrec 1+s` (1.1 с); C01 FAIL — фрагментации ClientHello работают, fake-подмена — нет.
- ФАКТ: `--out-range`/`--lua-desync` неизвестны `winws.exe` (help: «unknown option -- out-range=-d10») — опции winws2/Lua. P03 упал на hostlist (cygwin не открыл `@files/...`).
- ФАКТ (протокол): SOCKS5-ответ CONNECT = 10 байт — нужен полный дренаж (иначе `WRONG_VERSION_NUMBER`); TLS-контекст `CERT_NONE`, таймаут 5 с, `terminate()` в `finally`.
- ПРЕДПОЛОЖЕНИЕ снято: ciadpi работает от пользователя через SOCKS без raw-сокетов (C02/C03 OK).

## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: winws `--hostlist` — путь БЕЗ `@` (`@` только для `--dpi-desync-fake-*`).
- ФАКТ: `-b/--buf-size` у ciadpi по умолчанию 16384 (явно в C02/C03).
- ФАКТ: C02 + `FENnotKVN_Block_QUIC` (исх. UDP 443) — OK оба узла за 2.5 с; W01 python-проба FAIL (fake ≠ строгий TLS-рукопожатие) — нужен браузерный тест.
- `STOP_ALL_NET.bat` — автономный рубильник без Python/ИИ: UAC, taskkill трёх движков, sc stop/delete WinDivert(14), сброс прокси + InternetSetOption(37/39), правило, flushdns, Restart-NetAdapter. `proxy_off.bat` дублирует + сначала восстанавливает из `proxy_backup.json`.
- `fennotkvn_gui.py` (tkinter): СТАРТ/СТОП/СТОП ВСЁ/Автотест, плашки (on `#2e7d32`, err `#c62828`, off серый), живой лог, откат по `WM_DELETE_WINDOW`/`atexit`, кнопки по состоянию движка; `start_kvn.bat` — `pythonw` без консоли, UAC `Hidden`, отказ → пользовательский режим.
- ФАКТ (браузеры): `ProxyServer = socks=...` читается Chromium как SOCKS4 → ERR_CONNECTION_RESET; решение — PAC: `AutoConfigURL = http://127.0.0.1:1081/proxy.pac` (HTTP-сервер → `SOCKS5 :1080`), backup/restore и рубильник держат `AutoConfigURL`.
