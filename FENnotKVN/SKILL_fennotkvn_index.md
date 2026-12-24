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

> Ссылки на закон (`.clinerules` §0); разведка `CORE\SKILL_core_recon.md`, правка `CORE\SKILL_core_edit_gotchas.md` §0.

## 1. Домен
Инструмент обхода DPI. Три ОС-ветки: `windows\|android\|ios\`; списки `shared\lists\`, настройки `settings\`.

## 2. Два движка — выбор по правам (нюансы, 03.12.2026)
- **winws / winws2 (zapret-win-bundle)**: WinDivert64.sys → **админ-права обязательны**.
- **ciadpi (hufrea/byedpi)**: SOCKS :1080, пользовательский уровень. Windows-дельта: нет `-D/-F/-S/-Y`; `--fake` нестабилен.


## 3. Формат strategies.json
Профиль: `id`, `engine` (ciadpi|winws|winws2), `mode`, `priority` (1=первый), `args`.

## 4. Маркеры обновления
- `update_core.py` — релизы GitHub API; маркеры в §14–16.

## 5. Приёмка
py_compile с workdir, Select-String, `tests\test_fennotkvn.py` — **обязателен после правок Windows-модуля**.

## 6. Факты 03.12
- ФАКТ: C02/C03 OK (ciadpi); `--out-range`/`--lua-desync` — winws2.


## 7. Факты 03.12 (рубель и GUI)
- `--hostlist` без `@`; `-b` ciadpi 16384; C02+QUIC-блок OK.
- ФАКТ: победил **W01** (winws+WinDivert+QUIC, прозрачный); fallback C02.
- `STOP_ALL_NET.bat` — рубильник (UAC, taskkill, сброс прокси).

## 8. Умный автотест (03.12)
- ФАКТ `attempt()`: ciadpi 5 с; winws **2.8 с** + retry 2; 404 = достижимость.
- Автотест: ждать выхода процесса перед probe (WinDivert-хендл).
- `build_order` (admin): W01(1)>W02(99)>C02(3); W02 = `fake,multisplit`+`seqovl=681`+`badseq`+`fake-tls` (@files).
- Портативность: `__file__`/`%~dp0`; тесты после правок, бэкап `pre_`.

## 9. Android-контур (03.12, этап 2)
- `android\`: CMake+ndk-build → `hev-socks5-tunnel`; `cpp\byedpi` — pinned `078842` (v0.13).

## 10. Эталон дизайна и Portable (04.12)
- `LivingPlanetGalaxy`, палитра `#050D1E/#FFFBEB/#D97706`, клик по планете = старт/стоп; Pillow guard + Canvas fallback; bat → `runtime\pythonw.exe`.
- Runtime: embeddable x64 3.14.10, Pillow 13.0.0, tkinter (`tcl\`, `_tkinter.pyd`).

## 11. T01 + bypass_ru (04.12, ноги 5–6)
- `warp_gen.py`: wgcf-регистрация убрана (400 анти-абьюз); ключи base64 (hex→base64); get-pip.py — не в `windows\` (S1).
- sing-box 1.14 (check): `listen`+`listen_port`; `action: bypass` (`.ru/.рф/.su` + приватные); wg-outbound (1.13) → `endpoints`+`peers`; `reality`/`utls` — в `tls`; `BYPASS_TOGGLE_20261204`.

## 12. Универсальный T01 (04.12, нога 6, 41/41, маркер `T01_UNIVERSAL_20261204`)
- `warp_gen.py`: `.conf` ([Interface]/[Peer]), `vless://`/`trojan://` (`pbk`/`sid`/`sni`), mock для S8, автоподбор из `free_node_sources.json`.
- GUI кнопки `Ключ / Ссылка T01` + `Автоподбор`; S8 — 11 dry; `warp_profile.json`/`free_node_sources.json` — `.gitignore`.
- `._pth`: `..` + gui `sys.path`=dirname; `.`=cwd (isolated), старт из любого cwd, `S10_ForeignCwd_20261204`; S1 без `pre_*`.
- Android `bypass_ru` (по def.): switch+`node_key`, `excludeRoute` подсети API 31+, hosts-whitelist `.ru` ASCII (IDN — sing-box).

## 14. Нога 8
- Combobox (T01); старт без профиля → fetch+hint `T01_START_AUTOFETCH_20261204`; пинг 2s `T01_PING2S_20261204`; sources проверенные.

## 15. Нога 9: прямой прокси + IG + bat (56/56)
- `T01_DIRECT_PROXY_20261204`: ProxyEnable=1, ProxyServer=127.0.0.1:1080, ProxyOverride `<local>;...192.168.*`; restore+override; STOP_ALL_NET — из `proxy_backup.json` (`T01_PROXY_ROLLBACK_20261204`).
- `fetch_free_tunnel_node`: C03-фолбэк списков (`T01_C03FALLBACK_20261204`), живой IG 200/301/302 через sing-box, ≤25 (§16), стоп экземпляра (`T01_IGCHECK_20261204`).
- `start_FENnotKVN.bat` главный, `start_kvn.bat` обёртка (`T01_STARTBAT_20261204`); S12/S13 offline, fake winreg.

## 16. Нога 10 (этап 2, 62/62)
- `ANIM_STATES_20261204`: IDLE — кадр 0 `#94A3B8`; BUSY — `after(24)` мгновенно по кнопке; ACTIVE — `after(110)` `#4ADE80` «Защита активна • профиль <ID>».
- X/Twitter: 6 домена в `list-youtube.txt` (W01); `T01_REALITY_PRIORITY_20261204`: reality-first, shuffle, `progress` → GUI `T01_PROGRESS_CALLBACK_20261204`.

## 17. Нога 11 (этап 2, 69/69)
- `REMOTE_DOH_DNS_20261204`: `build_dns()` — remote DoH через туннель (`detour: warp`), `strategy: ipv4_only`, RU/private → local.
- `OUTBOUND_TYPE_GUARD_20261204`: `validate_outbound_type()` — допустимы `wireguard/vless/trojan/shadowsocks`, иначе `ValueError` (защита от `unknown outbound type:`).
- Решение 04.12: авто-парсинг нестабильных публичных подписок НЕ развиваем; опора на `verified`-источники (`0xRadikal`, `Au1rxx`, `barry-far`) + WARP/свой узел.
- README: пути актуальны (`windows\fennotkvn_win.py`, `windows\files\`, `windows\settings\config.json`); `c03_portion16.*` не найдены; тесты 69/69 (`D:\AI\tmp\fennotkvn_tests.log`).

## 18. Профильный скилл T01 (04.12)
- Выделен `FENnotKVN\SKILL_fennotkvn_t01.md`: туннель sing-box 1.14, DoH DNS через туннель (`detour`+`ipv4_only`), guard типа outbound, verified-источники, живой стенд `probe_ab_live.py` (rdns vs local DNS) и грабли/ступора ноги 11.

## 19. Направление НЕ конечное — скилл продолжения (04.12)
- `FENnotKVN\SKILL_fennotkvn_continuation.md`: статус этапов, разбор «почему локальная нога (qwen3.8) буксовала» (DNS-блок T01, парсер outbounds, слабые источники, AVD под LLM, tool-passthrough `llm_router`, преждевременные сборки), рабочий метод и порядок доведения.

## 20. Чистая архитектура T01 (05.12, нога 12)
- WARP-авторегистрация: `warp_gen.register_warp()` — эндпоинт `/v0a2483/reg` через C03 (SNI `api.cloudflareclient.com` режется DPI, обход через ciadpi SOCKS5); маркер `WARP_REG_20261205`; кнопка «Сгенерировать WARP» в GUI.
- T01 без ключа: `start()` НЕ сканирует публичные списки — сразу диалог вставки личного `vless://`/`trojan://`/`.conf` (`T01_KEY_IMPORT_20261205`).
- Единый стандарт анимации: `IDLE` → «Выключено» (кадр 0, статика); `BUSY` → плавный fade in/out (`_build_fade`, `after(90)`); `ACTIVE` → вращение планеты и спутников (`after(110)`) + подпись «РЕЖИМ: <ID>».
- Android: каркас встроенного sing-box — `app/libs/README_libbox.md` + условная зависимость `libbox.aar` (`LIBBOX_T01_20261205`); кнопка экспорта ссылки (`EXPORT_LINK_20261205`, буфер + Intent); планета-вращение + «РЕЖИМ: …».
- iOS: каркас `ios\FENnotKVN\` (SwiftUI планета 3 состояния, тумблер `bypass_ru`, `PacketTunnelProvider` + `TunnelManager` под `Libbox.xcframework`, диплинк-экспорт `DEEPLINK_EXPORT_20261205`, копия `probes_top.json`).
- Тесты Windows: 71/71 PASS. Сборка APK/Portable/iOS и push — НЕ выполнялись (по слову владельца).

## 21. Комфорт (05.12, нога 13)
- Умное разделение `T01` (`tunnel_only_ip_blocked`, по умолчанию True, хранится в `config.json`): при True через туннель идут только домены класса T01 из `files\probes_top.json` (Instagram/Facebook/Threads/LinkedIn/TikTok/WhatsApp/Zoom/…), остальное напрямую; при False — весь зарубеж через туннель. Реализация: `load_t01_domains()`, `route.final="direct"` + правило T01→warp + outbound `direct`; маркер `TUNNEL_ONLY_IP_BLOCKED_20261205`; чекбокс в GUI.
- Замер задержки при импорте ключа: `probe_instagram_rtt()` (`T01_KEY_RTT_20261205`) — отклик `https://www.instagram.com/` через временный порт 1082 → «Узел готов • N мс»; кнопка «Проверить ключ T01», авто-замер после импорта.
- Трей Windows: `pystray` 0.19.5 (установлен в `runtime\`) — меню Открыть/Старт/Стоп/Выход; сворачивание в трей. Автозапуск: `schtasks /Create /TN FENnotKVN_AutoStart /SC ONLOGON /RL HIGHEST /TR start_FENnotKVN.bat`, удаление при снятии галочки.
- Тесты Windows: **77/77 PASS**. Сборка APK/Portable/iOS и push — НЕ выполнялись (по слову владельца).

## 22. Гибридный AUTO + постоянная шпаргалка (05.12, нога 14)
- Профиль `AUTO` (`engine: hybrid`, `priority: 0`) — дефолт: `active_profile="AUTO"` в `config.json` + `load_config()` `setdefault("active_profile", "AUTO")`. Маркер `HYBRID_AUTO_20261205`.
- `fennotkvn_win.start_hybrid()`: всегда поднимает W01 (`winws.exe`, прозрачный DPI) и, при валидном `settings\warp_profile.json`, — `sing-box.exe` в `tunnel_only` + PAC (`start_t01_pac_server`) с маршрутизацией в SOCKS5 `127.0.0.1:1080` ТОЛЬКО доменов `load_t01_domains()` (Instagram/FB/Threads/LinkedIn/TikTok/…); YouTube/X/РФ — DIRECT. Без ключа — только W01, без ошибок. `attempt()` тестирует AUTO как W01.
- СТОП / `STOP_ALL_NET` глушат оба процесса (`winws.exe` + `sing-box.exe`) и восстанавливают реестр прокси.
- GUI: постоянная карточка-легенда `legend_lbl` (`#0B1933`/`#CBD5E1`) — `AUTO (Гибрид)` / `W01 (Быстрый DPI)` / `T01 (Туннель)`; ниже отдельная строка статуса («Готово» / «YouTube и X активны; для Instagram вставьте ключ T01» / «Гибрид активен: DPI + Туннель T01»). Легенда не перезатирается.
- Тесты Windows: **81/81 PASS**. Сборка — по слову владельца.

## 23. Релиз v1.0.0 (05.12.2026)
- Версия `1.0.0`: `windows\versions.json` (`app_version`), заголовок GUI `FENnotKVN v1.0.0`, `android\app\build.gradle.kts` `versionName="1.0.0"`, `ios\FENnotKVN\Info.plist` `CFBundleShortVersionString`, `README.md`.
- **v1.0.1 (патч, 05.12.2026):** Android `app_name`=FENnotKVN, `versionCode=2`/`versionName="1.0.1"`; GUI-заголовок `v1.0.1`; `versions.json` `app_version=1.0.1`/`update_version=2`; iOS `1.0.1`/bundle `2`; null-safe `MainActivity` (`runCatching`, `android.util.Base64`, `Mode.fromString` без throw); Windows GUI — async-старт (движок синхронно, прогрев 2.8 с + `netsh` + PAC в `Thread`, UI через `root.after(0,...)`), статус `netsh` вынесен в `_poll_fw_rule`. Урок — `SKILL_fennotkvn_grabli.md` §7.
- Архитектура: гибрид `AUTO` (W01 + sing-box `tunnel_only` + PAC по T01), быстрый DPI `W01`, туннель `T01` по ключу; `bypass_ru` + экономия трафика; трей/автозапуск; Android (ciadpi + задел libbox) и iOS (SwiftUI-каркас).
- **Грабли проекта — `FENnotKVN\SKILL_fennotkvn_grabli.md`.**
- Релизы `dist\`: `FENnotKVN-debug.apk`, `FENnotKVN_Portable\`, `FENnotKVN_iOS_src.zip`; тесты 81/81 PASS.

## 24. Живая карта линии (18.12.2026, метод — `SKILL_fennotkvn_line_probe.md`)
- **UDP/443 (QUIC) фильтруется** (UDP:53 отвечает, UDP:443 молчит) → Hysteria2/TUIC/AmneziaWG по транспорту не применимы.
- **SNI-DPI:** drop после ClientHello (YouTube/googlevideo/Meta/X/Discord/WhatsApp) и RST ~0.1 с (www.youtube, SoundCloud).
- **Meta DNS-фильтр** (instagram/facebook/whatsapp: система не резолвит, DoH резолвит); **Telegram web — IP/ASN-блок** (TCP timeout).
- **ИИ:** транспортно доступны, `403` = WAF/страна (T02), `gemini/qwen/github/hf` — 200.
- **ECH:** DoH `1.1.1.1` работает; `crypto.cloudflare.com`=ech.
- **Расхождения:** `config.active_profile="W01"` vs дефолт `AUTO` в скиллах; `winws2.exe` не используется; `T02` без `settings/t02_config.json` (генерится импортом — норма). Транспорты — `SKILL_fennotkvn_transports.md`; грабли — `SKILL_fennotkvn_grabli.md` §10.

## 25. Реализация v2.0.0 (18.12.2026)
- **Xray-core 26.11.9** установлен в `bin\xray.exe` (+ `geoip.dat`/`geosite.dat`); профиль **X01** (`engine:xray`, priority 2) для VLESS XHTTP/SplitHTTP/WS/gRPC; конфиг `settings/xray_config.json` генерирует `warp_gen.build_xray`; `xray run -test` → OK.
- `warp_gen.py`: парсинг `anytls://`, `hy2://`/`hysteria2://`, `tuic://`; sing-box outbounds anytls/hysteria2/tuic; хелперы `wants_xray`/`build_xray`.
- `strategies.json`: **W02_LUA** (`engine:winws2`, `--lua-desync`/`--hostlist-auto`), скрипты в `files\lua\` (zapret-lib/antidpi/auto/obfs).
- `googlevideo` → прямой DPI (`W01/W02/W02_LUA`), не обязательный туннель (`FEN_V2_DIRECT_DPI_20261218`).
- `line_diag.py` + GUI «Тест линии» / «Применить лучший режим под эту сеть»; `versions.json` = 2.0.0.
- Тесты: **86/88 PASS** (2 admin-only сценария S2/S6 пропущены без элевации), S17 = 12/12 PASS.
- Реализация/приёмка — `findings §15`, грабли — `grabli §11`.

## 26. Архитектуры вход/выход (entry/exit)
- `FENnotKVN\SKILL_fennotkvn_entry_exit_architectures.md` — архитектура точек входа/выхода направления (смежный профильный скилл).
