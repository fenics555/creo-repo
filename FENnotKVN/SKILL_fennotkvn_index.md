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
- `update_core.py` — релизы GitHub API.

## 5. Приёмка
py_compile с workdir, Select-String, `tests\test_fennotkvn.py` — **обязателен после правок Windows-модуля**.

## 6. Факты 03.12
- ФАКТ: C02/C03 OK (ciadpi); `--out-range`/`--lua-desync` — winws2.
- SOCKS5 дренаж; TLS `CERT_NONE`, таймаут 5 с.


## 7. Факты 03.12 (рубель и GUI)
- ФАКТ: `--hostlist` без `@`; `-b` ciadpi 16384; C02+QUIC-блок OK.
- ФАКТ: победил **W01** (winws+WinDivert+QUIC-блок, прозрачный); fallback C02.
- `STOP_ALL_NET.bat` — рубильник (UAC, taskkill, сброс прокси).

## 8. Умный автотест (03.12)
- ФАКТ `attempt()`: ciadpi wait 5 с; winws прогрев **2.8 с** + retry 2; probe: 404 = достижимость.
- Автотест ждёт выхода процесса перед probe (WinDivert-хендл).
- ФАКТ `build_order` (admin): W02(1)>W01(2)>C02(3); W02 = `fake,multisplit`+`seqovl=681`+`badseq`+`fake-tls` (@files), QUIC как W01.
- ФАКТ портативности: `__file__`/`%~dp0`; тесты обязательны после правок, бэкап `pre_`.

## 9. Android-контур (03.12, этап 2)
- `android\`: CMake+ndk-build → `hev-socks5-tunnel`; `cpp\byedpi` — pinned `078842` (v0.13).
- `assets\strategies.json` — только ciadpi, C02/C03 первыми. Kotlin `byedpi\strategy\`: Repo/Tester/AutoSelector. Gradle — по слову владельца.
- ФАКТ: AVD из агента при LLM запрещён (OOM); тесты `testDebugUnitTest` (jdk17).
- Грабли: Gradle 8.4 — JDK ≤21 (`tools\jdk17`), не JBR 25.

## 10. Эталон дизайна и Portable (04.12)
- `LivingPlanetGalaxy`, палитра `#050D1E/#FFFBEB/#D97706`, шаги с fade без секунд, клик по планете = старт/стоп.
- GUI: Pillow guard + Canvas fallback, `iconbitmap`; bat → `runtime\pythonw.exe`.
- Runtime: embeddable x64 3.14.10, Pillow 13.0.0, tkinter (`tcl\`, `_tkinter.pyd`).
- GUI тень, карточка `#0B1933/#CBD5E1`; `AppUserModelID` до `tk.Tk()`; Android icon `#050D1E`.
- Portable: 313 файла, pre_*=0, `D:\AI`=0, `log_path`=`data/log`.
- Приёмка: S0 — предпроверка чужого движка (`EXTERNAL ENGINE RUNNING`).

## 11. T01 + bypass_ru (04.12, ноги 5–6)
- `warp_gen.py`: wgcf-регистрация убрана (400 анти-абьюз); ключи base64 (hex→base64); get-pip.py — не в `windows\` (S1).
- sing-box 1.14 (check): `listen`+`listen_port`; `action: bypass` (`.ru/.рф/.su` + приватные сети); wg-outbound (1.13) → `endpoints`+`peers`; `reality`/`utls` — в `tls`; `BYPASS_TOGGLE_20261204`.

## 12. Универсальный T01 (04.12, нога 6, тесты 41/41, маркер `T01_UNIVERSAL_20261204`)
- `warp_gen.py`: `.conf` ([Interface]/[Peer]), `vless://`/`trojan://` (`pbk`/`sid`/`sni`), mock для S8, автоподбор из `settings/free_node_sources.json`.
- GUI кнопки `Ключ / Ссылка T01` + `Автоподбор`; S8 — 11 dry; `warp_profile.json`/`free_node_sources.json` — `.gitignore`.
- `._pth`: строка `..` + gui `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`; `.`=cwd (isolated) — живой старт из любого cwd, маркер `S10_ForeignCwd_20261204`; тесты 44/44; S1-скан исключает `pre_*`.
- Android `bypass_ru` (по умолчанию ВКЛ): switch+key `node_key` (`vless://`/`trojan://`/`.conf` base64), `excludeRoute` подсети 10/172.16/192.168 (API 31+, `Build.VERSION_CODES.S`), hosts-whitelist `.ru` ASCII (IDN — только sing-box).
