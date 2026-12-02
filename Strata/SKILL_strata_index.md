---
name: strata_index
system: STRATA
description: Всё про локальный сервер Strata (модели Qwen3.8/Qwen3.6, порт 18500, ключ sk-strata, подключение Kilo Code/Cline); вход и решённые вопросы + что изучить, чтобы Strata работала как Ollama (автоподгрузка и смена модели «на лету» для любого клиента).
when: strata, страта, qwen3.8, qwen3.6, 18500, sk-strata, missing or wrong API key, subagent, субагент не работает, локальная модель, модель в оперативке, ollama-like, автоподгрузка модели, смена модели
priority: high
date: 02.12.2026
executor: Kilo
---

# SKILL: Strata (локальный сервер моделей)

## 1. Что это и где лежит (ФАКТ)
- **Strata** — локальный сервер инференса с OpenAI-совместимым API. Десктоп-приложение + CLI (control).
- **Данные/модели:** `D:\AI\Strata` (Models, packs, dflash2, calibrate, conversation-spill, Workspace).
- **Control (CLI/сервер):** `C:\Users\User\AppData\Local\Programs\Strata\control` (свой Python 3.12, `bin\strata.cmd`).
- **Движки:** `%LOCALAPPDATA%\Strata\components\engine\<ver>\strata.exe`, `strata-vision.exe`.
- **Конфиг приложения:** `%LOCALAPPDATA%\Strata\app-settings.json`, `%APPDATA%\Strata\settings.json` (оба: data_dir = `D:\AI\Strata`).
- **Профили запуска:** `%APPDATA%\Strata\profiles\app-1.json` (у десктопа `overrides.port = 18500`, `source_config` → native-instance).
- **Native-instance (run config, содержит `api_key` и `port`):** `C:\Users\User\.strata\data\native-instances\<uuid>.json`.
- **Модель по умолчанию:** `qwen3.8-flash-next-iq2_xs` (pack `D:\AI\Strata\packs\iq2_xs`, контекст **204800**, `kv int8`, `--vision`).

## 2. Подключение клиента (Kilo Code / Cline) (ФАКТ)
Провайдер в `C:\Users\User\.config\kilo\kilo.jsonc` (провайдер `"3"`):
```
"options": { "baseURL": "http://127.0.0.1:18500/v1", "apiKey": "<см. §3>" }
```
Плюс в корне конфига: `"subagent_model": "3/qwen3.8-flash-next-iq2_xs"` (иначе субагенты не пойдут на Strata).
Проверка живости: `Invoke-WebRequest http://127.0.0.1:18500/v1/models -Headers @{Authorization="Bearer <key>"}` → `200` + список моделей.

## 3. Ключ доступа (sk-strata) — где брать (ФАКТ, ГЛАВНОЕ)
- Сервер требует `Authorization: Bearer <api_key>`. Оба endpoint (18500 control и 47831 desktop host) дают **401** при неверном ключе.
- **Ключ ротируется** при перезапуске/`--new-key`. Ключ берётся сервером из `--api-key`, `STRATA_API_KEY`, `api_key` в run-config или приватного preset.
- **Где найти актуальный ключ:** открыть `%APPDATA%\Strata\profiles\app-1.json` → поле `source_config` (путь) → в этом JSON поле **`api_key`**. Пример (актуальный на 02.12.2026, но НЕ хранить в репозитории — только путь): `C:\Users\User\.strata\data\native-instances\<uuid>.json`.
- Формат ключа: `sk-strata-...` (генерируется `access.new_key()`), либо hex-строка (как в native-instance).
- После смены ключа: обновить `apiKey` в `kilo.jsonc` (провайдер `3`) и **перезагрузить окно Kilo Code** — запущенная сессия держит провайдер в кэше и продолжит давать `missing or wrong API key` до reload.

## 4. Уже решённые вопросы (проверено)
1. **`strata: cannot reach Strata server: URLError`** (CLI `strata status`) → сервер не запущен/порт другой. Проверить слушателей `Get-NetTCPConnection -State Listen`, процесс control (`python.exe … Strata\control`).
2. **`missing or wrong API key` после перезапуска Strata** → ключ ротировался. Взять новый из native-instance (§3), обновить `kilo.jsonc`, перезапустить Kilo.
3. **Субагенты Kilo не идут на Qwen** → задать `subagent_model = 3/qwen3.8-flash-next-iq2_xs` (и/или передавать `provider:"3"`).
4. **Разделение портов:** `18500` — control/OpenAI API (python, `strata.py`); `47831` — desktop host (UI, `/v1` тоже с auth); движок `strata.exe --serve` слушает внутренне и проксируется control-сервером. `8080` (в старом run-config) сейчас не слушает.
5. **Ollama живёт отдельно** на `11434` (провайдер `"2"` в kilo.jsonc) — это не Strata.
6. **Vision:** `strata-vision.exe` с `mmproj-Qwen3.8-Flash-Next-BF16.gguf`; ключ `ui_vision_enabled`.
7. **RAM:** `STRATA_RAM_KEEP_GIB=8` в run config; `ram-budget-0217.done`; свободная память проверяется `Get-CimInstance Win32_OperatingSystem`.

## 5. Что ИЗУЧИТЬ: сделать Strata «как Ollama» (автоподгрузка/смена модели на лету)
Цель: любое приложение (Kilo/Cline/иное) обращается к одному endpoint; сервер сам грузит нужную модель в RAM/VRAM и выгружает/меняет другую.
- **Где смотреть код:** `control\serve\server.py`, `control\serve\server_parts\http_api.py`, `control\serve\runconfig.py`, `control\strata_control\` (управление, `runtime`, `profiles`).
- **Вопросы для разведки:**
  - Поддерживает ли `/v1/models` выбор модели и есть ли management-API «load/unload model»?
  - Как работает мультимодельность: один движок на порт (как `qwen36-custom` на своём порту) или роутер?
  - Что делает `strata runtime start|status|stop` и `strata launch` (сохранённые профили/алиасы — `aliases: ["iq2_xs"]`).
  - Роль шлюза `stand_gateway.py` (порт **11510**, REGISTRY/route) из стенда — сейчас **не запущен**; возможно, он и есть маршрутизатор моделей.
  - Env: `STRATA_API_KEY`, `STRATA_URL`, `STRATA_ENGINE`, `STRATA_CLOUDFLARED` — какие ключи принимает сервер и как задать «ключ не нужен для localhost».
- **Желаемое поведение (спека):** единый base URL; при запросе модели, которой нет в RAM — загрузка из `D:\AI\Strata\Models`; при нехватке RAM/VRAM — выгрузка LRU; список установленных моделей на лету; единый ключ/без ключа для loopback.

## 6. Полезные команды
- Живость: `Get-NetTCPConnection -State Listen | ? LocalPort -eq 18500`
- Проверка API: `Invoke-WebRequest http://127.0.0.1:18500/v1/models -Headers @{Authorization="Bearer <key>"}`
- Ключ: прочитать `source_config` из `%APPDATA%\Strata\profiles\app-1.json`, затем `api_key` из него.
- Логи десктопа: `%LOCALAPPDATA%\Strata\logs\desktop-*.log`; лог движка: `%LOCALAPPDATA%\Strata\install\strata-iq2_xs.log`.

## 7. Ограничение ресурсов CPU/GPU (замер 02.12.2026, применено)
- **CPU:** ключа ограничения % загрузки НЕТ — управление числом worker'ов: `--pool-workers N` (default 0 = все физ. ядра), `--pool-affinity all|auto|p-cores`, `--pool-cores LIST` (pinning), `--aux-cpus SET`, `--no-host-worker` (host-поток вне дренирования), `--prefill CHUNK` (потолок пика prefill). На 24 ядрах (285K, гибрид 8P+16E): `--pool-workers 14 --no-host-worker` = дренирование ≤58%, гарантированный запас ≥4 ядер; `--prefill 256` режет пики.
- **GPU:** `--vram-reserve-mib N` — свободный VRAM; hot-изменение POST `/v1/vram` `{"reserve_mib":N}` работает только при opt-in `vram_elastic` (иначе 400; 409 = движок занят). Ключа ограничения % утилизации нет — 98% во время генерации штатны. `flash_attn` — только диагностический `--native-flash-attn-short` (ctx≤256); `gpu_layers`/`ubatch_size` в native-движке нет.
- **UI-профиль:** `ui_resource_profile = "work"` — режим «Оставить запас для моей работы» (`presets.py:105`); autotune считает reserve/RAM-wish обещанием (`autotune.py:716–731`). `"performance"` = full speed.
- **Приоритет процесса:** ключа в движке нет; `BelowNormal` фиксируется скриптом `D:\AI\tools\agent\strata_low_prio.ps1` (адресно по PID, для `strata`/`rustingstrata`).
- **Применено 02.12.2026** (run-config app-1 → native-instance `eccfe15b-...json`): `work`, `--pool-workers 14`, `--no-host-worker`, `--prefill 256`, `--vram-reserve-mib 1600`; флаги действуют со следующего запуска движка, приоритет уже применён (PID 11376).
