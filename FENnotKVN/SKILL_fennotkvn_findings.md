---
name: fennotkvn-findings
system: FENnotKVN
description: Use when: FENnotKVN — находки живой разведки свободных туннелей (VLESS+Reality/Trojan/SS/Hysteria2), блокировки линии, аудит проекта.
when: FENnotKVN, T01, free_node_sources, sing-box, hysteria2, reality, VLESS, аудит, probe_ab_live, DNS-блок
priority: medium
date: 04.12.2026
executor: Kilo
---
# FENnotKVN — находки (разведка + живой опыт + аудит)

> Закон `.clinerules`; карта `FENnotKVN\SKILL_fennotkvn_index.md`; разведка `CORE\SKILL_core_recon.md`. Дата: 04.12.2026.

## 1. Свободные источники узлов (ФАКТ, GitHub API 04.12)
- `0xRadikal/Free-v2ray-Configs` — `verified/configs.txt`, `top100.txt`, `protocols/{vless,trojan,shadowsocks,hysteria2}.txt`.
- `Au1rxx/free-vpn-subscriptions` — `output/v2ray-base64.txt` (verified ~2000; mix: vless 908, hy2 182, tuic 20).
- `MahanKenway/Freedom-V2Ray` — `configs/{vless,trojan,ss}.txt`.
- `barry-far/V2ray-Config` — `Splitted-By-Protocol/{vless,trojan}.txt` (уже в проекте).
- Прямой `raw.githubusercontent.com` с линии — OK 200 (скачивание без C03).

## 2. Движок sing-box 1.14.7 (ФАКТ, `bin\sing-box.exe`)
- Теги: `with_quic`, `with_utls`, `with_wireguard` → поддержаны hysteria2/tuic/reality/utls/wireguard.
- Hysteria2 outbound: `obfs` salamander/gecko, `realm`, `disable_chrome_parrot`, `up/down_mbps`, `hop_interval`.
- AmneziaWG в mainline НЕ поддержан (форки: LxBox/Mihomo; клиенты wgtunnel).
- ФАКТ 18.12.2026: боевая сборка — `sing-box 1.14.7` (`go1.26.11`), `ciadpi 17.3`; `winws.exe` версия НЕТ ДАННЫХ без элевации; `winws2.exe` лежит, но engine `winws2` не подключён ни одним профилем (см. `fennotkvn_transports`).
- Схема проекта (`warp_gen.build_singbox`): `endpoints`+`peers` (wg 1.13+), `action: bypass`, `tls.reality`/`tls.utls`; inbound mixed 1080.

## 3. Поведение линии (ФАКТ, живой опыт 04.12)
- `www.instagram.com` НЕ резолвится (DNS-блок); `example.com` — OK.
- Прямой TCP до свободных узлов: A (vless/trojan/ss) ~142/548 (26%) достижимы; B (hysteria2) ~10/344 (3%) порт открыт (UDP не измерялся).
- Контроль (sing-box `direct` + SOCKS5-проба) верен: `example.com` HTTP/1.1 200 за 0.18 с.

## 4. Грабли живого стенда (`D:\AI\tmp\probe_ab_live.py`)
- `unknown outbound type:` = в `outbounds` попал полный конфиг вместо outbound (строить outbound, не config).
- `probe()` обязан ловить исключения (SOCKS5Error), иначе падает весь прогон.
- TCP-скан параллелить (ThreadPool, 64 воркера) — 548 узлов за ~18 с; последовательно — минуты.
- Брать `verified/` (непроверенные `all/` почти мертвы).

## 5. Аудит проекта (ФАКТ 04.12)
- `README.md`: пути актуализированы (`windows\fennotkvn_win.py`, `windows\files\`, `windows\settings\config.json`) — stale `shared\lists\`/`engine\` убраны (04.12, рабочая копия).
- `ios\`, `shared\`, верхний `settings\` — ПУСТЫ; списки в `windows\files\list-youtube.txt`.
- `c03_portion16.*` не найдены в `D:\AI\tools\FENnotKVN` (чистка не требуется); множество `pre_*` (gitignore).
- git tools: M gui/warp_gen/config/test/list-youtube/.gitignore; ?? probes_top.json (2), test_x25519.py — не закоммичено.
- `dist\`: `FENnotKVN-debug.apk` 8204371 + `pre_` 7063191 (gitignore). Индекс §16: ANIM_STATES (IDLE/BUSY/ACTIVE), reality-first — нога 10 завершена.

## 6. Выводы
- Свободные публичные узлы на линии: большинство TCP-блок → для T01 опираться на `verified` списки + WARP/свой узел.
- Hysteria2 (UDP) — риск блокировки UDP; нужен отдельный UDP-тест.
- Живой стенд довести (фикс outbound) для честной проверки tunnels.

## 7. Решение 04.12 (этап 2, нога 11, 69/69)
- Авто-парсинг нестабильных публичных подписок НЕ развиваем: экономим время; опора на `verified`-источники (`0xRadikal`, `Au1rxx`, `barry-far`) + WARP/свой узел.
- `warp_gen.build_dns()`: remote DoH через туннель (`detour: warp`), `strategy: ipv4_only` (маркер `REMOTE_DOH_DNS_20261204`).
- `warp_gen.validate_outbound_type()`: guard `wireguard/vless/trojan/shadowsocks` (маркер `OUTBOUND_TYPE_GUARD_20261204`).
- Тесты Windows-модуля: 69/69 PASS (`D:\AI\tmp\fennotkvn_tests.log`).

## 8. Профильный скилл T01
- Туннельная логика, DoH DNS через туннель, guard типа outbound, живой стенд и ступора — `FENnotKVN\SKILL_fennotkvn_t01.md`.

## 10. Релиз v1.0.0 (05.12.2026)
- Единая версия `1.0.0` (versions.json, GUI-заголовок, Android versionName, iOS Info.plist, README).
- **v1.0.1 (патч):** единая `1.0.1` (versions.json/`update_version=2`, GUI-заголовок, Android `versionCode=2`, iOS bundle `2`); Android-бренд `app_name`=FENnotKVN; устранён краш запуска (null-safe `MainActivity`); Windows — плавная анимация СТАРТ (фоновый запуск+прогрев). Детали и грабли — `SKILL_fennotkvn_grabli.md` §7.
- Сборка 3 релизов `dist\` (Portable, APK, iOS-src.zip); тесты 81/81 PASS; выгрузка `PRIVAT_FENnotKVN.git` (subtree `fennotkvn-export`).
- Сводка граблей проекта — `FENnotKVN\SKILL_fennotkvn_grabli.md`.

## 9. Баги и реальность узлов (04.12, нога 11, живой аудит)
- **GUI-баг (исправлен):** `t01_auto`/`start` брали прокси `127.0.0.1:1080` при ЛЮБОМ запущенном движке; W01 (winws) — прозрачный, SOCKS :1080 нет → скачивание источников падало → «no sources or no network». Фикс: `_fetch_proxy()` — прокси только для `ciadpi`/`sing-box` (`T01_FETCHPROXY_20261204`).
- **Баг выборки (исправлен):** `fetch_free_tunnel_node` собирал всего `MAX_CANDIDATES=25` сырых узлов из ~3200. Фикс: `COLLECT_CAP=5000` + параллельный TCP-префильтр по ВСЕМ reality/rest (`T01_TCP_PREFILTER_20261204`), затем ≤25 живых.
- **Баг парсинга fp (исправлен):** VLESS-ссылки несут `fp`, а парсер читал `fingerprint` → Reality без uTLS. Фикс: `params.get("fp", params.get("fingerprint",""))` (vless+trojan).
- **Mock (исправлен):** `main`/`ensure_warp` сохраняли mock-профиль (127.0.0.1:51820) как боевой → блокировал переподбор. Фикс: mock не сохраняется; `has_real_node()` (`T01_REALNODE_GUARD_20261204`).
- **РЕАЛЬНОСТЬ УЗЛОВ (ФАКТ 04.12):** контроль (direct) `example.com` = HTTP 200 (0.13s) — стенд/линия живы. Но по свободным узлам **0/24** (`reality 6`, `vless_tls 6`, `trojan 6`, `ss 6`) открыли `example.com`; production-автоподбор — 0/25 reality. Порт TCP открыт (375 reality «alive»), но туннель не поднимается. Вывод: свободные публичные узлы на линии сейчас НЕ работают (мертвы или DPI режет proxy-хендшейк). Для Instagram нужен свой ключ (`vless://`/`trojan://`) через «Ключ / Ссылка T01».
- **Зависание окна (исправлено, 05.12):** автоподбор T01 (`fetch_free_tunnel_node`, теперь ~2–4 мин) выполнялся СИНХРОННО в UI-потоке Tk → окно «не отвечает» + осиротевший `sing-box` (`ig_check_config.json`, порт 1082). Фикс: `t01_auto`/`start` — подбор в фоновом потоке, UI-обновления через `root.after` (`T01_ASYNC_FETCH_20261205`); `rest` префильтруется только при нехватке reality; строка статуса и карточка показывают «Включается туннель, ждите…» с прогрессом, чтобы не выглядело зависанием.
- **Режимы в UI (05.12, Windows+Android):** под планетой/в статусе — имя режима, а не «Остановлено»: Windows `_mode_name()` → «Туннель активен • Профиль T01» / «DPI-защита активна • Профиль W01», индикатор «Туннель/DPI-защита: PID …» (`MODE_LABEL_20261205`), после автоподбора — «Туннель готов • Профиль T01 — нажмите СТАРТ»; Android `status_protecting` = «Защита активна • <стратегия>» / `status_stopped` = «Остановлено» + пульсация кнопки (`startPulse`/`stopPulse`) при активной защите. Android-туннеля T01 нет (только ciadpi C02/C03).

## 11. Живая карта линии 18.12.2026 (метод — `line_probe`, замер 5–7 с/пробу)
- **UDP/443 (QUIC) фильтруется глобально:** UDP:53 к `1.1.1.1`/`8.8.8.8` отвечает (2 A), а UDP:443 к `1.1.1.1`, `8.8.8.8`, Google, Cloudflare — все TIMEOUT. Вывод: Hysteria2/TUIC/AmneziaWG на линии **неприменимы по транспорту**.
- **SNI-DPI двоякий:** тихий drop после ClientHello (TLS висит 7 с) — `youtube.com`, `googlevideo`, `redirector.googlevideo`, `i.ytimg`, `instagram`, `facebook`, `x.com`, `discord`, `whatsapp`; активная RST-инъекция (~0.1 с) — `www.youtube.com`, `soundcloud.com`.
- **DNS-фильтр только у Meta:** `www.instagram.com`, `www.facebook.com`, `web/www.whatsapp.com` — системный DNS не даёт IP, DoH даёт (`SYS_FAIL_DOH_OK`). Обычные CDN `DIFF` (система vs DoH) — гео, не блок.
- **Telegram (web):** TCP:443 timeout на `149.154.167.99` = **IP/ASN-блок**, winws не поможет — только туннель.
- **Доступны напрямую (TLS+HTTP без обхода):** `twitch.tv` 301, `open.spotify.com` 302, `threads.net` 301.
- **DoH на линии работает** через `1.1.1.1`; **ECH** отдаёт `crypto.cloudflare.com`, `cloudflare.com` — нет.

## 12. googlevideo — SNI-drop, НЕ IP-blackhole (опровержение старого §2 probes_top)
- ФАКТ 18.12.2026: `googlevideo.com`/`redirector.googlevideo.com` — **TCP connect OK**, обрыв на TLS (timeout 7 с). Это SNI-drop, а не blackhole IP.
- Следствие: запись `probes_top.json` «IP-блоковка, fake-tls не помогает — только туннель» **устарела**; `googlevideo` в `list-youtube.txt` покрывается `winws` fake-tls.

## 13. ИИ-платформы: 403 = WAF/страна, не DPI
- ФАКТ: TLS OK у всех; `chatgpt.com`/`api.openai.com`/`api.anthropic.com`/`chat.deepseek.com` → **HTTP 403** (Cloudflare/WAF/страна), `claude.ai` 302, `gemini.google.com`/`chat.qwen.ai`/`github.com`/`huggingface.co` → **200**.
- Вывод: транспортно ИИ не блокированы; лечится **T02** (смена страны выхода), а не winws. Подробности выбора — `fennotkvn_transports` §3.

## 14. Живой research-замер 18.12.2026 (IPv6/CDN/DoH/DoQ/движки)
- **IPv6 недоступен:** `local_v6=None`; `2001:4860:4860::8888`, `2606:4700:4700::1111`, `::1001` → `OSError` (нет маршрута). IPv6-обход неприменим.
- **CDN TLS1.3 достижим:** Cloudflare `104.16.133.229` 0.07с, Fastly `146.75.117.57` 0.11с, Gcore `92.223.84.84` 0.06с, Akamai `23.216.134.139` 0.11с — OK; `aws.amazon.com` `13.33.235.119` TIMEOUT (SNI-блок или не-edge).
- **DoH:** `dns.google`, `cloudflare-dns.com`, `dns.adguard-dns.com`, `doh.sb` — OK (2 A); `dns.quad9.net` — HTTPError.
- **DoQ (UDP/853):** google/quad9 = TIMEOUT при живом udp53 → DNS-over-QUIC на линии режется (как и весь UDP, кроме 53).
- **ECH:** апексы CDN `no_ech`; `ech` только у `crypto.cloudflare.com` (см. §3 t01).
- **winws2:** 79 флагов, `--lua-desync/--out-range/--payload/--hostlist-auto`; классического `--dpi-desync` нет. **winws:** 115 флагов `--dpi-desync-*`. **sing-box 1.14.7:** есть anytls/shadowtls/hysteria2/tuic/naive/httpupgrade/ech; нет splithttp(0)/amnezia(0).
- Вывод: локальный слой — `winws2`+lua; вход/выход — Reality/AnyTLS/ShadowTLS; CDN-фронтинг возможен (edge достижим), но XHTTP — только через отдельный `xray.exe`. Детали — `fennotkvn_transports` §9–10, `fennotkvn_entry_exit_architectures`.

## 15. Реализация v2.0.0 и живая приёмка (18.12.2026)
- **Xray-core 26.11.9** скачан с официального GitHub (`Xray-windows-64.zip`), `xray.exe` + `geoip.dat`/`geosite.dat` в `bin\`; `xray run -test` на XHTTP = `Configuration OK.`
- **Генерация:** `warp_gen.build_xray` (X01) и `build_singbox` для anytls/hysteria2/tuic; `sing-box check` rc=0 для трёх.
- **line_diag.py живой прогон:** 5.5 с, best=T01; youtube/googlevideo/instagram/x/discord=`sni_drop`, twitch/gemini/github=`ok`, telegram=`ip_block`, chatgpt=`waf`; DoH google/cloudflare=True; UDP53=REPLY/UDP443=TIMEOUT; CDN 4/4 TLS1.3; ipv6=False; ech=ech.
- **Тесты:** 86/88 PASS; 2 FAIL — admin-only S2/S6 (`not admin`), не связаны с кодом; S17 = 12/12 PASS.
- Git: `D:\AI\tools` commit `96f89c6`; push заблокирован pre-push хуком на `plm_reader/ui/plm/widget3d.js` (чужая нога), затем хук обновлён владельцем — push `e72ebc3..96f89c6`.
