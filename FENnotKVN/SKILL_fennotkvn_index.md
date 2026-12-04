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
- Перебор: сначала ciadpi (без прав), WinDivert второй эшелон.

## 3. Формат strategies.json
Профиль: `id`, `engine` (ciadpi|winws|winws2), `mode`, `priority` (1=первый), `args`.

## 4. Маркеры обновления
- `update_core.py` — проверка релизов GitHub API.

## 5. Приёмка
py_compile с workdir, Select-String, `tests\test_fennotkvn.py` — **обязателен после правок Windows-модуля**; отчёт в `log\reports\`.

## 6. Факты 03.12
- ФАКТ (v2): C02/C03 OK (ciadpi); C01 FAIL — `--fake` не работает.
- ФАКТ: `--out-range`/`--lua-desync` — winws2, не `winws.exe`.
- ФАКТ: SOCKS5 — полный дренаж; TLS `CERT_NONE`, таймаут 5 с.


## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: winws `--hostlist` без `@`; `-b` у ciadpi 16384; C02 + QUIC-блок — OK оба за 2.5 с.
- ФАКТ: победил **W01** (winws+WinDivert+QUIC-блок, прозрачный); fallback C02.
- `STOP_ALL_NET.bat` — рубильник (UAC, taskkill, сброс прокси); `proxy_off.bat` — restore.

## 8. Умный автотест (03.12)
- ФАКТ `attempt()`: ciadpi wait 5 с; winws прогрев **2.8 с** + retry 2; `direct_probe`: 404 = дост; узлы `CTRL_HOST`/`CTRL_HOST2`/`REDIR_HOST` (`redirector.googlevideo.com`).
- ФАКТ: автотест ждёт выхода процесса перед probe (WinDivert-хендл).
- ФАКТ `build_order` (admin): W02(1)>W01(2)>C02(3); W02 = `fake,multisplit`+`seqovl=681`+`badseq`+`fake-tls` (@files), QUIC как W01.
- ФАКТ портативности: `__file__`/`%~dp0`; тесты обязательны после правок, бэкап `pre_`.

## 9. Android-контур (03.12, этап 2)
- Корень `android\`: CMake+ndk-build → `hev-socks5-tunnel`; `cpp\byedpi` — pinned `078842` (v0.13).
- `assets\strategies.json` — только ciadpi, C02/C03 первыми. Kotlin `byedpi\strategy\`: Repo/Tester/AutoSelector. Gradle — по слову владельца.
- ФАКТ: AVD из агента при LLM запрещён (OOM); владельцу — ручные bat; тесты `testDebugUnitTest` (jdk17).
- Грабли: Gradle 8.4 — JDK ≤21 (`tools\jdk17`), не JBR 25.

## 10. Эталон дизайна и Portable (04.12)
- `LivingPlanetGalaxy`, палитра `#050D1E/#FFFBEB/#D97706`, шаги с fade без секунд, клик по планете = старт/стоп.
- GUI: Pillow guard + Canvas fallback, `iconbitmap`; bat → `runtime\pythonw.exe`.
- Runtime: embeddable x64 3.14.10, Pillow 13.0.0, tkinter (`tcl\`, `_tkinter.pyd`).
- GUI тень мягкая, карточка `#0B1933/#CBD5E1`; `AppUserModelID("FENnotKVN.Client.1")` до `tk.Tk()`; Android icon `#050D1E`.
- Portable: 313 файла, pre_*=0, `D:\AI`=0, `log_path`=`data/log`; ярлык vbs.
- Приёмка 04.12: тесты 22/22 PASS; S0 — предпроверка чужого движка (`tasklist`), маркер `EXTERNAL ENGINE RUNNING`; repo clean.

## 11. T01 + bypass_ru (04.12, нога 5)
- `warp_gen.py`: cryptography X25519 (`public_key().public_bytes(Raw)`), ladder удалена (графля p=29); pip в runtime через get-pip; get-pip.py НЕ в `windows\` — ломает S1.
- T01 sing-box 1.14: mixed inbound :1080 + wg outbound; `bypass_ru` (default True): route direct `.ru/.рф/.su` + RU-домены + `ip_is_private`; False → у W01/W02 снимаются `--hostlist`; GUI маркер `BYPASS_TOGGLE_20261204`; стоп sing-box — `terminate()+wait`.
- ФАКТ 04.12: прямая регистрация `api.cloudflareclient.com/v0a2158/reg` — DPI рвёт handshake по SNI; через W01/C03 — 400 `Invalid registration request` (анти-абьюз wgcf); wgcf без релизов-бинарников (404). S8 — до слова владельца. Тесты: 40/37 PASS, S9 offline — зелёная.
