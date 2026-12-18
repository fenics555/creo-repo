---
name: fennotkvn-line-probe
system: FENnotKVN
description: Use when: живая неразрушающая диагностика линии/DPI в FENnotKVN — снять карту «сервис -> механизм блокировки» (DNS-фильтр, SNI drop/RST, UDP/QUIC-фильтр, IP/ASN-блок, WAF-403), проверить DoH/ECH, оценить применимость обхода.
when: FENnotKVN, диагностика линии, DPI, SNI, RST, drop, QUIC, UDP 443, DoH, ECH, DNS-фильтр, IP-блок, WAF, probe, карта доступности
priority: high
date: 18.12.2026
executor: Kilo
---
# FENnotKVN — живая карта линии (line probe)

> Закон `.clinerules`; индекс направления `FENnotKVN\SKILL_fennotkvn_index.md`; находки и выводы — `FENnotKVN\SKILL_fennotkvn_findings.md`; матрица транспортов — `FENnotKVN\SKILL_fennotkvn_transports.md`.

## 1. Домен
Воспроизводимый неразрушающий замер: для каждого целевого домена определить **реальный механизм ограничения на текущей линии** и выбрать слой обхода. Только чтение сети, без изменения системного прокси. Рабочая папка замеров — `D:\AI\tmp\` со скриптом, **удаляемым после замера**.

## 2. Привычки (правила)
- Один факт — один признак. Не смешивать «сайт недоступен» с причиной: DNS, TCP, TLS-SNI, UDP, WAF — разные механизмы.
- DNS `DIFF` (системный IP != DoH IP) — это **CDN-гео**, НЕ блок. Блок DNS = `SYS_FAIL_DOH_OK` (система не дала IP, DoH дал) или `STUB` (0.0.0.0/127.0.0.1).
- Блок по SNI различать по времени: **RST ~0.1 с** = активная инъекция; **TIMEOUT (виснет 3–7 с)** = тихий drop после ClientHello.
- Фильтр QUIC доказывается **контролем**: `UDP:53` к 1.1.1.1/8.8.8.8 отвечает -> UDP в принципе ходит; `UDP:443` к нескольким разным хостам молчит -> UDP/443 (QUIC) фильтруется.
- WAF ≠ DPI: TLS OK + HTTP **403** = отказ приложения/страны (Cloudflare/WAF), лечится сменой страны (T02), а не winws.
- Тайм-ауты TLS мерить дважды: короткий (3 с) и подтверждающий (7 с), чтобы отделить «медленно» от «режут».
- Прогон параллельный (ThreadPool), суммарно 5–15 с; длинный запуск — `Start-Process` detach с логом (`.clinerules` §4.5), не `python -c`.

## 3. Инструменты и методы (проверено 18.12.2026)
- **DNS:** `socket.getaddrinfo(name,443)` (системный) + DoH JSON `https://1.1.1.1/dns-query?name=..&type=A` (fallback `9.9.9.9`, `ssl` unverified, timeout 2.5 с).
- **TCP:443:** `socket.create_connection(ip,443,timeout=3)` -> OK / TIMEOUT / REFUSED.
- **TLS-SNI:** `SSLContext(PROTOCOL_TLS_CLIENT)` + `wrap_socket(server_hostname=name)`, `check_hostname=False`, `CERT_NONE`; классификация OK / RST / TIMEOUT / SSLERR; подтверждение с `timeout=7`.
- **HTTP-код:** после TLS — ручной `GET / HTTP/1.1` через TLS-сокет (`Host: <domain>`), чтение первой строки статуса.
- **UDP/443:** UDP-сокет `connect((ip,443))`, отправка 600 байт, `recv` 1.5 с -> REPLY / TIMEOUT / ICMP_RESET.
- **UDP-контроль:** реальный DNS-пакет на `1.1.1.1:53` и `8.8.8.8:53` (ожидаем REPLY) — дискриминатор «UDP разрешён / QUIC режут».
- **ECH:** DoH `type=HTTPS` (запись 65) -> подстрока `ech` в JSON (`crypto.cloudflare.com`=ech, `cloudflare.com`=нет на 18.12.2026).
- **Группы целей:** видео/медиа; соцсети/мессенджеры; ИИ/API (список — в findings §11–13).

## 4. Интерпретация (таблица решений)
| Признак замера | Механизм | Слой обхода |
|---|---|---|
| `SYS_FAIL_DOH_OK` / `STUB` | DNS-фильтр | DoH через туннель (T01), remote DNS |
| TCP OK + TLS **TIMEOUT** | SNI-drop | winws fake-tls/multisplit (W01/W02), затем T01 |
| TCP OK + TLS **RST** | SNI-RST | winws fake-tls (W01/W02) |
| TCP **TIMEOUT** | IP/ASN-блок | только туннель T01/T02 |
| UDP:53 OK, UDP:443 TIMEOUT | QUIC-фильтр | UDP-транспорты (Hysteria2/TUIC/WG) не применять |
| TLS OK + HTTP **403** | WAF/страна | смена страны выхода (T02) |
| TLS OK + HTTP 200/301/302 | доступен | direct, туннель не нужен |

## 5. Крах-протокол
- DoH недоступен (403/offline) — мерить только системным DNS, причину DNS-блока помечать **НЕТ ДАННЫХ**.
- `socket.timeout` на всех UDP:443 — не путать с «порт закрыт»: это фильтр либо отсутствие QUIC; вывод подтверждать UDP:53-контролем.
- `python -c` в консоли запрещён — только файл-скрипт; после замера скрипт и логи удалить из `D:\AI\tmp\`.

## 6. Проба
Эталон 18.12.2026 (5–7 с прогон): DoH OK через `1.1.1.1`; YouTube `RST/drop`; Meta `SYS_FAIL_DOH_OK`+drop; Telegram TCP timeout; ИИ TLS OK (403=WAF); UDP:53=REPLY, UDP:443=TIMEOUT. Результаты сверять с `findings §11–13`.

## 7. Связи
Знание из `fennotkvn_transports` меняет выбор слоя обхода; из `fennotkvn_findings` — эталонные ожидания замера.

## 8. Расширенные методы (18.12.2026)
- **IPv6:** `socket(AF_INET6).connect((host,443,0,0))` к `2001:4860:4860::8888`/`2606:4700:4700::1111`; локальный v6 — `socket(AF_INET6,UDP).connect((...,53))` → `getsockname()[0]`. Ошибка `OSError` = нет маршрута/адреса.
- **CDN TLS1.3:** `SSLContext.minimum_version=TLSv1_3`, `wrap_socket(server_hostname=...)` к Cloudflare/Fastly/Gcore/Akamai/AWS; OK/TIMEOUT/RST.
- **DoH (универсально):** POST DNS-wire (`application/dns-message`) на `/dns-query`, ответ читать `answers=(data[6]<<8)|data[7]`; JSON (`application/dns-json`) — только для ECH (`type=HTTPS`).
- **DoQ (UDP/853):** UDP-проба к `8.8.8.8`/`9.9.9.9:853`; сравнивать с `udp53=REPLY` — TIMEOUT = DoQ фильтруется.
- **Возможности бинарников:** искать ASCII-токены (`re.finditer(rb"--[a-z0-9][a-z0-9\-]{2,30}")`) и подстроки (`lua-desync`, `dpi-desync`, `splithttp`, `amnezia`); НЕ запускать `winws/winws2 --help` (требуют элевации — `ResourceUnavailable`).
- **Правило:** если `winws --version` даёт `requires elevation` — версию не выдумывать, писать «НЕТ ДАННЫХ (нужна элевация)», а возможности брать из флагов бинарника.

## 9. Модуль `line_diag.py` (18.12.2026, v2.0.0)
- Реализован `windows\line_diag.py`: `run_probe()` — параллельный (ThreadPool), offline-safe, ~3–6 с; возвращает `services/cdn/doh/udp/ipv6/ech/best_mode`.
- `best_mode()`: `ip_block|dns_filter -> T01`, `sni_drop|sni_rst -> W02_LUA`, `waf -> T02`, иначе `W01`; QUIC-транспорты не рекомендует при `udp443=TIMEOUT`.
- GUI: кнопка «Тест линии» (фон) + окно-таблица + «Применить лучший режим под эту сеть» (ставит id в Combobox).
- Живой эталон 18.12: 5.5 с, best=T01; 5×`sni_drop`, 3×`ok`, 1×`ip_block`, 1×`waf`.
