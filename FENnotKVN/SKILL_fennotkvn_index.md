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
- `NEED_ENGINE_UPDATE` — нет OK контрольного HTTPS → движок устарел; пишется в лог (`log_path`).
- `update_core.py` — проверка релизов GitHub API.

## 5. Приёмка
py_compile с workdir, Select-String, `tests\test_fennotkvn.py` — **обязателен после правок Windows-модуля**; отчёт в `log\reports\`.

## 6. Факты 03.12
- ФАКТ: P01–P10 FAIL → `NEED_ENGINE_UPDATE`.
- ФАКТ (v2): C02/C03 OK (ciadpi); C01 FAIL — `--fake` не работает.
- ФАКТ: `--out-range`/`--lua-desync` — winws2, не `winws.exe`.
- ФАКТ (протокол): SOCKS5 CONNECT — полный дренаж; TLS `CERT_NONE`, таймаут 5 с.


## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: winws `--hostlist` без `@`; `-b` у ciadpi 16384; C02 + QUIC-блок — OK оба за 2.5 с.
- ФАКТ: победил **W01** (winws+WinDivert+QUIC-блок, прозрачный); fallback C02.
- `STOP_ALL_NET.bat` — рубильник (UAC, taskkill, сброс прокси); `proxy_off.bat` — restore.
- ФАКТ: PAC `127.0.0.1:1081/proxy.pac`.

## 8. Умный автотест (03.12)
- ФАКТ `attempt()`: ciadpi wait 5 с; winws прогрев **2.8 с** + retry 2; `direct_probe`: 404 = дост; узлы `CTRL_HOST`/`CTRL_HOST2`/`REDIR_HOST` (`redirector.googlevideo.com`).
- ФАКТ: автотест ждёт выхода процесса перед probe (WinDivert-хендл).
- ФАКТ `build_order` (admin): W02(1)>W01(2)>C02(3); W02 = `fake,multisplit`+`split-seqovl=681`+`badseq`+`fake-tls=files/tls_clienthello_www_google_com.bin`, QUIC как W01; первый OK → active.
- ФАКТ портативности: пути `__file__`/`%~dp0`; тесты обязательны после правок Windows-модуля, бэкап `pre_`.

## 9. Android-контур (03.12, этап 2)
- Корень `android\`: CMake `byedpi/*.c` + ndk-build → `hev-socks5-tunnel`; `cpp\byedpi` — pinned `078842` (v0.13).
- `assets\strategies.json` — только ciadpi, C02/C03 первыми. Kotlin `byedpi\strategy\` (маркер `// fennotkvn`): Repo/Tester/AutoSelector (`active_strategy`). Gradle — по слову владельца.
- ФАКТ: AVD из агента при LLM запрещён (OOM); владельцу — ручные bat; тесты `testDebugUnitTest` (jdk17).
- Грабли: Gradle 8.4 — JDK ≤21 (`tools\jdk17`), не JBR 25; C-обвязка под byedpi **v0.13 (078842)**.

## 10. Эталон дизайна и Portable (04.12)
- `LivingPlanetGalaxy`, палитра `#050D1E/#FFFBEB/#D97706`, шаги с fade без секунд, клик по планете = старт/стоп.
- GUI: Pillow guard + Canvas fallback, `iconbitmap` (ico 256/64/32/16), bat → `runtime\pythonw.exe`.
- Runtime: embeddable x64 3.14.10, Pillow 13.0.0, tkinter из системной (`tcl\`, `_tkinter.pyd`).
- ФАКТ 04.12: GUI тень мягкая (`0.28+0.72*min(1,..)`, `int(95*(1-light)^1.3)`), карточка `#0B1933/#CBD5E1` над кнопками (init/после автотеста); `AppUserModelID("FENnotKVN.Client.1")` до `tk.Tk()`; Android icon `#050D1E`.
- Portable `dist\FENnotKVN_Portable\`: 313, pre_*=0, `D:\AI`=0, `log_path`=`data/log`; ярлык vbs.
- Приёмка 04.12: тесты 22/22 PASS; S0 — предпроверка чужого движка (`tasklist`), маркер `EXTERNAL ENGINE RUNNING`; хендл WinDivert — одиночный; repo clean. Нога 3: push через `subtree split --prefix=FENnotKVN` → PRIVAT (`68e042c`); APK снят с индекса, split-ветку удалить; origin не трогать.
