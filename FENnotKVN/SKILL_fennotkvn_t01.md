---
name: fennotkvn-t01
system: FENnotKVN
description: Use when: FENnotKVN T01 — туннельный режим sing-box (VLESS+Reality/Trojan/WG), DoH DNS через туннель, обход IP-блока Instagram/X, живой стенд probe_ab_live.py, грабли и ступора.
when: FENnotKVN, T01, sing-box, warp_gen, build_dns, DoH, detour, ipv4_only, validate_outbound_type, unknown outbound type, free_node_sources, reality, instagram, probe_ab_live, rdns, DNS-блок
priority: high
date: 04.12.2026
executor: Kilo
---
# FENnotKVN — T01 (туннельный режим) и живой стенд

> Закон `.clinerules`; карта направления `FENnotKVN\SKILL_fennotkvn_index.md`; находки `FENnotKVN\SKILL_fennotkvn_findings.md`; разведка `CORE\SKILL_core_recon.md`, правка `CORE\SKILL_core_edit_gotchas.md` §0.

## 1. Домен
T01 = туннель `sing-box 1.14` для IP-блокируемых площадок (Instagram, Facebook, Threads, LinkedIn). Генератор профиля — `windows\warp_gen.py` → `settings\warp_config.json` + `settings\warp_profile.json`. Вход: `.conf` (WireGuard), `vless://`/`trojan://` (Reality/TLS), либо автоподбор из `settings\free_node_sources.json`.

## 2. Схема конфига sing-box 1.14 (build_singbox)
- inbound: `mixed` `127.0.0.1:1080`.
- outbound `tag: warp`: vless/trojan (Reality → `tls.reality`, utls → `tls.utls`); wireguard → `endpoints`+`peers` (1.13+).
- route: `final: warp`; при `bypass_ru` — `action: bypass` для `.ru/.рф/.su` + private-сети.

## 3. DNS через туннель (маркер REMOTE_DOH_DNS_20261204)
- `build_dns()`: remote DoH `{type: https, detour: warp}`, `final: remote`, `strategy: ipv4_only` (было `prefer_ipv4` — при DNS-блоке IPv6-попытки только тормозят).
- Правило: RU/локальные суффиксы → `local`.
- Зачем: `www.instagram.com` на линии НЕ резолвится системным DNS → без секции `dns` production-проба (urllib через HTTP-прокси) падает ещё до соединения.
- **ECH (18.12.2026):** ECH — свойство сайта (`ech` в HTTPS-RR), не движка; включается только при резолве через DoH. На линии DoH `1.1.1.1` работает; `crypto.cloudflare.com` отдаёт ech, `cloudflare.com` — нет. Не путать с локальной фрагментацией ClientHello в `winws` (это отдельный слой, см. `fennotkvn_transports` §4).

## 4. Guard типа outbound (маркер OUTBOUND_TYPE_GUARD_20261204)
- `validate_outbound_type(kind)` — допустимы `wireguard/vless/trojan/shadowsocks`, иначе `ValueError("unknown outbound type: ...")`.
- Причина: в массив `outbounds` попадал полный конфиг/невалидный тип → sing-box падал `unknown outbound type:`.

## 5. Источники узлов (решение 04.12)
- Опора на `verified`-списки: `0xRadikal/Free-v2ray-Configs`, `Au1rxx/free-vpn-subscriptions`, `barry-far/V2ray-Config` (5 URL в `free_node_sources.json`).
- Авто-парсинг нестабильных публичных подписок НЕ развиваем. Приоритет `VLESS + Reality`; Hysteria2 (UDP) на линии режется (~3% TCP-достижимых).
- Порядок отбора: reality-first, затем shuffle; TCP-ping 2 c перед живой IG-пробой.
- **Транспорты (18.12.2026, `fennotkvn_transports`):** Hysteria2/TUIC (QUIC) и AmneziaWG отсекать по транспорту — UDP:443 на линии фильтруется (UDP:53 отвечает, UDP:443 молчит), это не свойство узла. XHTTP/SplitHTTP требует `xray-core` (в `bin\` нет, sing-box 1.14 не умеет) — не строить на sing-box. Приоритет остаётся VLESS+Reality.

## 6. Живой стенд `D:\AI\tmp\probe_ab_live.py`
- Назначение: проверить, что узел реально открывает Instagram (HTTP 200/301/302).
- Метод: параллельный TCP-скан (ThreadPool 64) → последовательная проба через локальный SOCKS5 sing-box; capture stderr.
- **Различие с production (важно):** стенд пробует через SOCKS5 с `rdns=True` — DNS резолвит узел (remote DNS), поэтому секция `dns` ему НЕ нужна. Production `instagram_alive()` идёт urllib через HTTP-прокси → резолвит локально → нужна секция `dns` с DoH. Успех стенда НЕ доказывает production-путь по DNS.
- Обязательно: останавливать тестовые sing-box-процессы после прогона (`finally: stop`).

## 7. Грабли и ступора (живой опыт 04.12, нога 11)
1. **Стенд без DNS-секции ≠ production-путь.** `probe_ab_live.py` доказывает достижимость узла (rdns), но не проверяет локальный DNS. Для честной IG-пробы через production-путь нужна секция `dns` (см. §3).
2. **Устаревший аудит — не факт.** findings §5 («README устарел / мусор `c03_portion16.*`») оказался СТАРЫМ: README уже исправлен, `c03_portion16.*` в проекте нет. Перед действием по аудиту — свежая разведка диска (`.clinerules` §3.2).
3. **Тест, привязанный к точному числу источников, ломается при росте списка.** S8 ждал «ровно 2 URL barry-far» → FAIL при 5. Ассерт — по наличию обязательных репозиториев, а не по количеству.
4. **`python -c` в консоли запрещён** (`.clinerules` §4.5) — проверку импорта `socks` делать скриптом-файлом.
5. **Общий `SKILL_index.md` может иметь чужую незакоммиченную правку** — не подметать (`CORE\SKILL_core_parallel_legs.md`).

## 8. Проба
- `windows\tests\test_fennotkvn.py` (S8): dry `sing-box check`, проверка DNS `ipv4_only`+`detour`, guard outbound, offline-safe fetch. Эталон: 69/69 PASS (`D:\AI\tmp\fennotkvn_tests.log`).

## 9. Связи
- Правка/тесты Windows-модуля меняют решение здесь: `FENnotKVN\SKILL_fennotkvn_index.md` §5.
- Поведение линии, источники, аудит: `FENnotKVN\SKILL_fennotkvn_findings.md`.

## 10. Чистая архитектура (05.12, нога 12)
- **WARP-регистрация пробита** (`register_warp`, `/v0a2483/reg` через C03, `WARP_REG_20261205`) — но WG-туннель WARP на линии режется по UDP (см. findings §9). Регистрация сохранена как способ получить ключ; основной путь — импорт личного ключа.
- **Импорт ключа мгновенный** (`T01_KEY_IMPORT_20261205`): `start()` T01 без ключа открывает диалог `vless://`/`trojan://`/`.conf`; медленное сканирование списков не запускается.
- **Стандарт анимации** (Windows/Android/iOS): `Выключено` (статика) / `Подключение` (fade + шаги) / `Активно` (вращение + «РЕЖИМ: <ID>»).
- Android/iOS: каркас встроенного sing-box (`libbox.aar` / `Libbox.xcframework`) + диплинк-экспорт ссылки.
- Умное разделение (`tunnel_only_ip_blocked`, True по умолчанию): в туннель только домены класса T01 (`load_t01_domains` из `probes_top.json`), остальное напрямую; `route.final="direct"` + outbound `direct`. RTT-замер `probe_instagram_rtt` → «Узел готов • N мс». Трей `pystray` + автозапуск `schtasks`.
- Гибрид `AUTO` (`start_hybrid`): W01 (DPI) всегда + `sing-box` `tunnel_only` при ключе + PAC по доменам T01 (`start_t01_pac_server`); стоп глушит оба процесса.

## 11. Xray и мульти-протокол (18.12.2026, v2.0.0)
- **Xray-core 26.11.9** (`bin\xray.exe`): если вставлена `vless://...type=xhttp|splithttp|ws|grpc`, `warp_gen.wants_xray` → нативный `settings\xray_config.json` (`build_xray`: socks inbound :1080 + sniffing, streamSettings xhttp/ws/grpc/tls/reality, routing tunnel_only/bypass_ru, DoH `https+local://1.1.1.1`). GUI переключает профиль на **X01**; system proxy = 127.0.0.1:1080.
- **VLESS Reality / TCP** остаётся на sing-box (T01/T02).
- **sing-box 1.14.7** доп. outbounds: `anytls` (password+TLS), `hysteria2` (obfs/up/down/`alpn:h3`/insecure), `tuic` (uuid+password+`congestion_control`). Hysteria2/TUIC — только там, где UDP/QUIC открыт (на нашей линии UDP:443 режется).
- **Xray `geoip:private` + `domain:` для RU** в routing; `xray -test` проходит (S17).
