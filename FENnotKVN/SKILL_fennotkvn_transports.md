---
name: fennotkvn-transports
system: FENnotKVN
description: Use when: выбор транспорта обхода в FENnotKVN под тип блокировки — Reality, XHTTP/SplitHTTP, Hysteria2/TUIC, AmneziaWG, ECH, winws/winws2/ciadpi, sing-box 1.14, xray-core.
when: FENnotKVN, транспорты, Reality, XHTTP, SplitHTTP, Hysteria2, TUIC, AmneziaWG, WireGuard, ECH, DoH, sing-box 1.14, winws2, lua-desync, xray, winws, ciadpi
priority: medium
date: 18.12.2026
executor: Kilo
---
# FENnotKVN — матрица транспортов 2026 (что чем поддержано)

> Закон `.clinerules`; индекс `FENnotKVN\SKILL_fennotkvn_index.md`; живой замер — `FENnotKVN\SKILL_fennotkvn_line_probe.md`; реализация T01/T02 — `FENnotKVN\SKILL_fennotkvn_t01.md`; грабли — `SKILL_fennotkvn_grabli.md`.

## 1. Домен
Какой транспорт/слой обхода применять под конкретный тип блокировки и что реально поддержано текущими бинарниками `windows\bin\`. Основной принцип: **слой выбирается по типу блокировки** (line_probe), а не «чем привыкли».

## 2. Поддержка движками (ФАКТ по бинарникам, 18.12.2026)
- **sing-box 1.14.7** (`go1.26.11`): теги `with_utls, with_quic, with_wireguard, with_acme, with_clash_api, with_tailscale, with_naive_outbound, with_openvpn`.
  - Поддержано: VLESS+Reality (`tls.reality`), uTLS (`tls.utls`), Trojan, Shadowsocks, WireGuard (`endpoints`+`peers`, 1.13+), Hysteria2/TUIC (QUIC), DoH (`type:https`), `rule_set`, `route.default_domain_resolver`.
  - **НЕ поддержано:** XHTTP/SplitHTTP (это транспорт **Xray-core**; `xray.exe` в `bin\` НЕТ), AmneziaWG (не в mainline — форки/клиенты).
- **winws / winws2** (zapret-win-bundle, WinDivert, нужна элевация): winws — `--dpi-desync=fake,multisplit,multidisorder,seqovl,badseq,md5sig,autottl,fake-tls,fake-quic`. **`winws2.exe` лежит (657920 B), но НЕ подключён ни одним профилем** — а он даёт `--lua-desync`, `--out-range`, `--payload`.
- **ciadpi 17.3** (hufrea/byedpi, SOCKS :1080, без админа): `--split/--disorder/--tlsrec/--fake/--auto/--hosts`; нет `-D/-F/-S/-Y`, `--fake` нестабилен.

## 3. Выбор транспорта по типу блокировки
| Тип блокировки (line_probe) | Рабочий транспорт/слой | Движок |
|---|---|---|
| SNI drop/RST (TLS) | TLS-фрагментация: fake-tls + split/multisplit/seqovl | **winws W01/W02** (прозрачно), ciadpi (SOCKS) |
| DNS-фильтр | DoH через туннель (`detour`+`remote`/`ipv4_only`) | **sing-box T01** |
| IP/ASN-блок | VLESS+Reality (приоритет), Trojan | **sing-box T01** |
| QUIC/UDP/443 фильтр | UDP-транспорты **НЕ применять** (Hysteria2/TUIC/WG режутся) | — |
| WAF / страна (HTTP 403) | полный туннель со сменой страны | **sing-box T02** |

## 4. ECH (Encrypted Client Hello)
- ECH — свойство **сайта** (`ech` в HTTPS-RR), не движка; включается только при резолве через **DoH**, поддерживающий Encrypted DNS (на линии DoH через `1.1.1.1` работает).
- ФАКТ 18.12.2026: `crypto.cloudflare.com` отдаёт `ech`, `cloudflare.com` — нет. Применять только к площадкам с опубликованным ech-config; на прочих SNI виден и режется как обычно.
- Связка: `winws` уже дробит ClientHello (fake-tls) — это «локальный» аналог; ECH добавляет скрытие SNI у ECH-площадок поверх DoH.

## 5. Практические выводы
- **Hysteria2/TUIC/AmneziaWG** на этой линии бесполезны по транспорту (UDP:443 молчит при живом UDP:53) — не строить профили, не тратить перебор узлов.
- **XHTTP** без `xray.exe` недоступен; если нужен — отдельно положить xray-core и вести как новый engine, а не ломать sing-box.
- **AUTO-маршрутизация:** W01 всегда + sing-box `tunnel_only` по `probes_top.json` через PAC; предпочтительно заменить статический список на `rule_set`/geosite и держать РФ/видео на `direct`.
- **T02** (`settings/t02_config.json`) — для WAF/страны; файл генерится импортом ключа, в чистом checkout отсутствует (это норма).

## 6. Крах-протокол
- `unknown outbound type:` — в `outbounds` попал конфиг/невалидный тип (guard `validate_outbound_type`, см. t01 §4).
- Profil на Hysteria2 «не поднимается» — сначала UDP:443-контроль (line_probe), иначе это не баг узла.
- `winws2` не стартует — нужна элевация и поддержка `--lua-desync` в сборке бандла; новой кнопкой не ломать W01.

## 7. Проба
Сверить с `fennotkvn_line_probe` §6: transport должен соответствовать признаку блокировки. Версия движков — `sing-box version`, `ciadpi --version`; `winws --version` требует админа (НЕТ ДАННЫХ без элевации).

## 8. Связи
`fennotkvn_line_probe` (тип блокировки) задаёт строку таблицы §3; `fennotkvn_t01` — как собрать выбранный транспорт.

## 9. Мировые протоколы 2025–2026 (что и против чего)
> Уровень: ПРЕДПОЛОЖЕНИЕ (внешний веб-поиск недоступен — exa 403/docs JS), если не указано иное; поддержка движком — ФАКТ по бинарникам (§10).
- **VLESS+Reality** — стелс под чужой TLS 1.3 (X25519), без своего домена/сертификата; лучший против SNI-фильтров; поддержан sing-box (`tls.reality`+utls).
- **VLESS+XHTTP (SplitHTTP)** — раздельные upload/download HTTP-потоки, дружит с CDN (Cloudflare); транспорт **Xray-core**, в sing-box НЕ поддержан (`splithttp`=0), `xray.exe` в `bin\` нет.
- **Shadowsocks-2022 + ShadowTLS v3** — SS2022 со стенкой ShadowTLS (маскировка под реальный TLS-сайт); в sing-box строки `shadowtls`/`shadowsocks` присутствуют (поддержка вероятна).
- **AnyTLS** — TLS-мультиплекс с маскировкой; в sing-box токен `anytls` обилен (843) — поддержан.
- **NaïveProxy** — Chrome network stack (HTTP/2-3 CONNECT), максимально «как браузер»; тег сборки `with_naive_outbound` + токен `naive`.
- **Trojan-Go / Cloak** — Trojan-over-TLS с мультиплексом; зрелые, но старее Reality по стелсу.
- **AmneziaWG 1.5/2.0** — обфускация WG (junk Jc/Jmin/Jmax + кастомные H1–H4); против WG-DPI, но UDP на линии режется, а `amnezia` в sing-box отсутствует → на нашей линии не приоритет.
- **Outline / Psiphon / MASQUE (HTTP/3)** — MASQUE/Outline на QUIC/UDP (на линии режется); Psiphon многотранспортный (резерв), но не как основной канал.

## 10. Живая проверка движков 18.12.2026 (ФАКТ)
- **sing-box 1.14.7 токены:** anytls 843, shadowtls 239, hysteria2 757, tuic 375, naive 242, httpupgrade 23, reality 166, utls 1776, ech 336, openvpn 2182, tor 7925, ssh 2160, shadowsocks 1050, vless 223, trojan 169, masque 8; **splithttp=0, amnezia=0**. Вывод: сильный арсенал TLS/Reality/AnyTLS/ShadowTLS; XHTTP и AmneziaWG — нет.
- **winws2.exe — 79 длинных флагов:** `--lua-desync`,`--lua-init`,`--lua-gc`,`--out-range`,`--in-range`,`--payload`,`--payload-disable`,`--hostlist-auto*`(fail-threshold/time/incoming/retrans),`--filter-l7/l4/l3`,`--ipset`,`--reasm-disable`,`--intercept`,`--ctrack-*`,`--wf-*`. Классического `--dpi-desync` НЕТ — winws2 работает на Lua-модели (zapret2).
- **winws.exe — 115 флагов** `--dpi-desync-*` (fake-tls/fake-quic/multisplit/seqovl/split-pos/fooling/autottl/ttl/dup/ipfrag/udplen) — «классика» уже подключена (W01/W02).
- **Следствие:** локальный слой без VPS усиливается переходом на `winws2`+lua; XHTTP/AmneziaWG не строить без отдельного бинарника.

## 11. xray-core как движок X01 (18.12.2026, ФАКТ)
- Установлен **Xray-core 26.11.9** (`bin\xray.exe`, `geoip.dat`, `geosite.dat`); профиль **X01** (`engine:xray`, priority 2): VLESS XHTTP/SplitHTTP/WS/gRPC, нативный `settings\xray_config.json`.
- **Кому какой движок:** Reality/TCP/AnyTLS/Hy2/TUIC → sing-box (T01/T02); XHTTP/SplitHTTP/WS/gRPC → xray (X01); SNI-фрагментация → winws/winws2.
- **winws2 + Lua:** скрипты `files\lua\` (zapret-lib/antidpi/auto/obfs) обязательны для `--lua-desync`; без них профиль W02_LUA не запускается (guard в `fennotkvn_win.launch`).
- Синтаксис winws2 из официального `preset2_example.cmd`: `--lua-init=@files/lua/zapret-lib.lua`, `--blob=quic_google=@files/quic_initial_www_google_com.bin`, `--filter-l7=tls`, `--lua-desync=fake:...:tls_mod=...`.
