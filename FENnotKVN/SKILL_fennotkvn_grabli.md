---
name: fennotkvn-grabli
system: FENnotKVN
description: Use when: грабли и подводные камни FENnotKVN — @ перед .bin, @ в hostlist, DNS-блок/DoH, Embeddable Python, AppUserModelID, AVD, UDP WARP, запрет промежуточных сборок.
when: FENnotKVN, грабли, gotcha, winws, dpi-desync, hostlist, DoH, sing-box, embeddable python, pth, AppUserModelID, AVD, WARP, UDP, сборка
priority: high
date: 05.12.2026
executor: Kilo
---
# FENnotKVN — грабли (сводка проекта)

> Закон `.clinerules`; индекс направления `FENnotKVN\SKILL_fennotkvn_index.md`; T01 — `SKILL_fennotkvn_t01.md`.

## 1. Движок DPI (winws / ciadpi)
- **`@` обязателен** перед бинарным файлом: `--dpi-desync-fake-tls=@files/...` (без `@` winws читает как текст).
- **`@` ЗАПРЕЩЁН** в `--hostlist=files/list-youtube.txt` (путь без `@`).
- Пути `files/...` — относительно `cwd` (запуск из `windows\`), не относительно exe.
- WinDivert требует **прав администратора**; ciadpi — нет. W01 — прозрачный DPI без системного прокси; прогрев автотеста `2.8 с`.

## 2. Туннель sing-box 1.14 (T01)
- **DNS-блок:** `www.instagram.com`/`www.facebook.com` не резолвятся системным DNS → обязательна секция `dns` с remote DoH через туннель: `{"type":"https","detour":"warp"}` + `strategy: "ipv4_only"` (`REMOTE_DOH_DNS_20261204`).
- **Валидация outbound:** полный конфиг/невалидный тип в `outbounds` → `unknown outbound type:`. Guard `validate_outbound_type` (`OUTBOUND_TYPE_GUARD_20261204`).
- **`fp` vs `fingerprint`:** в VLESS-ссылках uTLS-отпечаток — параметр `fp` (иначе Reality без uTLS).
- **`route.final="direct"`** требует явного outbound `{"type":"direct","tag":"direct"}` (иначе `default outbound not found: direct`).
- **Стенд rdns ≠ production:** `probe_ab_live.py` резолвит DNS на узле (`rdns=True`), production-проба (urllib через HTTP-прокси) — локально; успех стенда НЕ доказывает production-путь.
- **WARP:** регистрация `/v0a2483/reg` через C03 работает; WG-туннель режется по UDP (2408/500/1701, IPv6) → не поднимается. Старый `/v0a2158/reg` закрыт (400).
- **Публичные узлы:** 0/59 по всем типам (TCP-порт открыт, туннель мёртв). Ставка — свой ключ.
- **Префильтр:** параллельный TCP-скан по ВСЕМ узлам (`COLLECT_CAP=5000`, `T01_TCP_PREFILTER_20261204`), не 25 сырых.

## 3. Embeddable Python (runtime\)
- В `runtime\python314._pth` обязательна строка `..`.
- В `fennotkvn_gui.py` — вставка каталога скрипта в `sys.path` до импорта соседних модулей.
- Запуск из любого cwd; `pip` есть (`python -m pip`).

## 4. Windows GUI
- **Иконка на панели задач:** `ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("FENnotKVN.Client.1")`.
- **Долгий автоподбор** T01 — в фоне (`root.after`), иначе окно «не отвечает» (`T01_ASYNC_FETCH_20261205`).
- **Системный прокси:** страховка `proxy_backup.json` + чистый откат.
- **`python -c` в консоли запрещён** (`.clinerules` §4.5) — только скрипт-файл.

## 5. Android / эмулятор
- **AVD:** не запускать графический эмулятор из агента при работающей локальной LLM (OOM); лимиты `-memory 2048 -gpu swiftshader_indirect`.
- **`libbox.aar`** нет в ассетах релиза sing-box (только APK/CLI); собирается (`make lib_android`) — условная зависимость.
- Android-белый список byedpi — ASCII (`.рф`/`.su` только в sing-box rules).

## 6. Процесс / сборка
- **Запрет промежуточных сборок:** APK/Portable/`subtree split` — один раз в финале по таблице evidence (~20 мин на цикл).
- **git subtree:** экспорт `git subtree split --prefix=FENnotKVN`, не трогая общий `origin` (`D:\AI\tools`).
- **Массовая правка:** dry-run + `git diff`.
