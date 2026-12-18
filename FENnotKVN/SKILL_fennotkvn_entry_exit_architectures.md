---
name: fennotkvn-entry-exit-architectures
system: FENnotKVN
description: Use when: проектирование входов/выходов/цепочек обхода в FENnotKVN — прямой вход vs РФ-мост/Relay vs CDN-фронтинг (Cloudflare/Gcore/Fastly), IPv6-туннели, DoH/DoQ/DNSCrypt/fakeip; трёхслойная архитектура (локальный winws2 → маршрутизатор sing-box → защищённые вход/выход).
when: FENnotKVN, entry, exit, relay, вход, выход, цепочка, мост, РФ-VPS, CDN, Cloudflare Workers, Gcore, Fastly, SNI-routing, IPv6, DoH, DoQ, DNSCrypt, fakeip, rule_set, Reality, XHTTP, архитектура
priority: high
date: 18.12.2026
executor: Kilo
---
# FENnotKVN — архитектуры Entry / Relay / Exit

> Закон `.clinerules`; индекс `FENnotKVN\SKILL_fennotkvn_index.md`; замер — `SKILL_fennotkvn_line_probe.md`; транспорты — `SKILL_fennotkvn_transports.md`; реализация — `SKILL_fennotkvn_t01.md`.

## 1. Домен
Как строить маршрут «клиент → (вход) → [релей] → (выход) → сервис» под конкретный тип блокировки, и какие каналы (CDN, IPv6, DNS) реально доступны на линии. Выбор — по признаку блокировки из `line_probe`, а не «по привычке».

## 2. Трёхслойная модель (решение направления)
- **Слой 1 — локальный, без VPS.** `winws2` lua-desync (фрагментация ClientHello, fake-tls/fake-quic, seqovl, `--hostlist-auto`), fallback `ciadpi`. Бьёт SNI drop/RST (YouTube/X/Cloudflare) без внешнего сервера. Плюс DoH для ECH-площадок.
- **Слой 2 — умный маршрутизатор.** `sing-box` `rule_set`/geosite + `fakeip` + remote DoH (`detour`, `ipv4_only`); `tunnel_only` в туннель только заблокированное, РФ/видео — `direct`.
- **Слой 3 — защищённые вход/выход.** Приоритет `VLESS+Reality`; `XHTTP` только через отдельный `xray.exe`; CDN-Worker-релей; РФ-мост → зарубежный Exit. UDP-транспорты исключить (на линии UDP режется).

## 3. Варианты точек входа/выхода
| Архитектура | Суть | Плюс | Минус / риск |
|---|---|---|---|
| Прямой вход | клиент → зарубежный узел (Reality/SS/AnyTLS) | просто, минимум звеньев | зарубежный ASN/ТСПУ может душить трансграничный канал |
| РФ-мост (Relay) | клиент → RU VPS с белым IP (Yandex/VK Cloud) → зарубежный Exit по внутреннему туннелю | белый вход, ровнее трансграничный участок, скрыт клиент, можно менять Exit без смены входа | нужен RU VPS; правовые/абонентские риски; два узла |
| CDN-фронтинг | клиент → CDN edge (Cloudflare/Gcore/Fastly) → Worker/origin → Exit | edge достижим, IP CDN не в блоке | ToS CDN; не любой TCP (WS/XHTTP); латентность; нужен домен |
| IPv6-туннель | v6-only маршрут в обход v4-ТСПУ | обход IPv4-фильтров | на линии IPv6 НЕТ (см. §5) — неприменимо |
| DNS-канал | DoH/DoQ/DNSCrypt + fakeip | скрытие DNS-запросов | DoQ режется; DoH работает |

## 4. CDN-фронтинг и Worker-релеи (что реально с линии)
- ФАКТ 18.12.2026 (`line_probe`): TLS1.3 edge Cloudflare/Fastly/Gcore/Akamai = OK (0.06–0.11 с); `aws.amazon.com` = TIMEOUT (SNI-блок или не-edge).
- Пригодны: Cloudflare Workers/Pages (WS-релей), Gcore/Fastly edge. Ограничение: CDN проксирует HTTP(S)/WS, не произвольный TCP; `VLESS+WS`/`XHTTP` — через Worker, а не голый Reality.
- ECH: апексы CDN `no_ech`; `ech` есть у отдельных хостов (`crypto.cloudflare.com`) — ECH только поверх DoH и только у публикующих ech-config.

## 5. IPv6 и альтернативные DNS-каналы (ФАКТ 18.12.2026)
- **IPv6 недоступен:** локального v6 нет, внешние `2001:4860:4860::8888`/`2606:4700:4700::1111` → `OSError` (нет маршрута). IPv6-обход неприменим.
- **DoH работает:** `dns.google`, `cloudflare-dns.com`, `dns.adguard-dns.com`, `doh.sb` (2 A); `dns.quad9.net` — HTTPError.
- **DoQ (UDP/853) режется:** udp853 google/quad9 = TIMEOUT при живом udp53 → DNS-по-QUIC не применять.
- **fakeip + DoH** в `sing-box` — рабочий DNS-слой маршрутизации; DNSCrypt — только если есть отдельный резолвер (НЕТ ДАННЫХ на линии).

## 6. Рекомендуемая связка под типы блокировок
- SNI drop/RST → Слой 1 (`winws2`/W01-W02); туннель не нужен.
- DNS-фильтр (Meta) → Слой 2 remote DoH + Слой 3 Reality-выход.
- IP/ASN-блок (Telegram) → Слой 3 Reality (прямой вход или РФ-мост).
- WAF/страна (ChatGPT/DeepSeek 403) → Слой 3 полный туннель со сменой страны (T02); CDN-фронтинг страны не меняет.
- QUIC/UDP → не строить (транспорт режется).

## 7. Крах-протокол
- «Туннель не поднимается» на UDP-транспорте — сначала UDP:53 vs UDP:443-контроль (`line_probe`), это не баг узла.
- CDN-релей «рвётся» — проверить TLS1.3 edge (`line_probe`); CDN не проксирует голый TCP/Reality.
- XHTTP «unknown transport» — нет `xray.exe`; не подменять движком sing-box (у него `splithttp`=0).
- РФ-мост: не хранить ключи Exit на входе в открытом виде; вход и выход — разные провайдеры/регионы.

## 8. Проба
Сверить с `SKILL_fennotkvn_line_probe` §2 (каналы) и `SKILL_fennotkvn_transports` §2 (движки). Эталон 18.12: IPv6 нет, DoH есть, DoQ нет, CDN TLS1.3 есть (кроме AWS-сэмпла).

## 9. Связи
`line_probe` даёт тип блокировки → строка §6; `transports` — каким движком собрать вход/выход; `t01` — сборка туннеля.
