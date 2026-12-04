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

> Ссылки на закон (`.clinerules` §0); разведка `SKILL_recon.md`, правка `SKILL_edit_gotchas.md` §0.

## 1. Домен
Инструмент обхода DPI. Три ОС-ветки: `windows\|android\|ios\`; списки `shared\lists\`, настройки `settings\`.

## 2. Два движка — выбор по правам (нюансы, 03.12.2026)
- **winws / winws2 (zapret-win-bundle)**: WinDivert64.sys → **админ-права обязательны**.
- **ciadpi (hufrea/byedpi)**: SOCKS :1080, пользовательский уровень. Windows-дельта: нет `-D/-F/-S/-Y`; `--fake` нестабилен.
- **Правило**: перебор — сначала ciadpi (без прав), WinDivert второй эшелон.

## 3. Формат strategies.json
Профиль: `id`, `engine` (ciadpi|winws|winws2), `mode`, `priority` (1=первый), `args`.

## 4. Маркеры обновления
- `NEED_ENGINE_UPDATE` — ни один профиль не дал OK контрольному HTTPS → движок устарел; пишется в лог (`config.json` `log_path`).
- `update_core.py` — проверка релизов GitHub API, бэкап перед `versions.json`.

## 5. Приёмка
py_compile с workdir, Select-String, `tests\test_fennotkvn.py` — **обязателен после правок Windows-модуля**; отчёт в `log\reports\`.

## 6. Факты 03.12
- ФАКТ: P01–P10 все FAIL → `NEED_ENGINE_UPDATE`.
- ФАКТ (v2): C02/C03 OK (ciadpi); C01 FAIL — `--fake` не работает.
- ФАКТ: `--out-range`/`--lua-desync` — опции winws2/Lua, не `winws.exe`.
- ФАКТ (протокол): SOCKS5 CONNECT — полный дренаж; TLS `CERT_NONE`, таймаут 5 с.


## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: winws `--hostlist` без `@`; `-b` у ciadpi 16384; C02 + QUIC-блок — OK оба за 2.5 с.
- ФАКТ: победил **W01** (winws+WinDivert+QUIC-блок, прозрачный); fallback C02.
- `STOP_ALL_NET.bat` — рубильник (UAC, taskkill, WinDivert(14), сброс прокси, flushdns); `proxy_off.bat` — restore.
- `fennotkvn_gui.py` (tkinter): СТАРТ/СТОП/Автотест, `atexit` (дизайн — §10).
- ФАКТ: `socks=` → Chromium как SOCKS4; PAC `127.0.0.1:1081/proxy.pac`.

## 8. Умный автотест (03.12)
- ФАКТ `attempt()`: ciadpi wait 5 с; winws прогрев **2.8 с** + retry 2; `direct_probe`: 404 = дост.
- ФАКТ: автотест ждёт выхода процесса перед probe (WinDivert-хендл).
- ФАКТ `build_order` (admin): W01 первым, C02 резерв; первый OK → `active_profile`.
- ФАКТ портативности: пути `__file__`/`%~dp0`; тесты обязательны после правок Windows-модуля, бэкап `pre_`.

## 9. Android-контур (03.12, этап 2)
- Корень `android\`: CMake `byedpi/*.c` + ndk-build → `hev-socks5-tunnel` (клон heiher); `cpp\byedpi` — pinned `078842` (v0.13).
- `assets\strategies.json` — только ciadpi, C02/C03 первыми. Kotlin `byedpi\strategy\` (маркер `// fennotkvn`): Repo/Tester/AutoSelector (`active_strategy`). Gradle — по слову владельца.
- ФАКТ 04.12: AVD из агента при работающей LLM запрещён (OOM); владельцу — ручные bat; тесты `gradlew testDebugUnitTest` (jdk17); AEHD 2.2.
- ФАКТ: APK `dist\` 8.18 МБ; тесты 9/9 PASS.
- Грабли: Gradle 8.4 требует JDK ≤21 (`tools\jdk17`) — JBR 25 не тянет Kotlin-DSL; C-обвязка под byedpi **v0.13 (078842)**, не v0.17.3.

## 10. Эталон дизайна и Portable (04.12)
- `LivingPlanetGalaxy` (180 кадров, `after(38)`), палитра `#050D1E/#FFFBEB/#D97706`, шаги с fade без секунд, клик по планете = старт/стоп.
- GUI: Pillow guard + Canvas fallback, `iconbitmap` `fennotkvn.ico` (256/64/32/16), дефолт W01, bat приоритет `runtime\pythonw.exe` (фолбэк системный).
- Runtime: embeddable x64 3.14.10, Pillow 13.0.0, tkinter из системной установки (`tcl90`/`tcl9tk90`/`zlib1`/`_tkinter.pyd`/`tcl\`).
- ФАКТ 04.12: GUI тень `135`; `AppUserModelID("FENnotKVN.Client.1")` до `tk.Tk()`; Android icon `#050D1E` + 3 орбиты, APK 7.06 МБ.
- Portable `dist\FENnotKVN_Portable\`: 313, pre_*=0, `D:\AI`=0, `log_path`=`data/log`; ярлык `create_shortcut.vbs`.
- Приёмка 04.12: тесты 21/21 PASS, repo clean.
