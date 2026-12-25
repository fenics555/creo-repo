---
name: llm_strata_index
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
- **Реанимация стека (после перезагрузки):** `SKILL_llm_strata_revive.md`

- **Модель по умолчанию:** `qwen3.8-flash-next-iq2_xs` (pack `D:\AI\Strata\packs\iq2_xs`, контекст **204800**, `kv int8`, `--vision`).

## 2. Подключение клиента (Kilo Code / Cline) (ФАКТ)
Провайдер в `C:\Users\User\.config\kilo\kilo.jsonc` (провайдер `"3"`):
```
"options": { "baseURL": "http://127.0.0.1:18500/v1", "apiKey": "<см. §3>" }
```
Плюс в корне конфига: `"subagent_model": "3/qwen3.8-flash-next-iq2_xs"` (иначе субагенты не пойдут на Strata).
Проверка живости: `Invoke-WebRequest http://127.0.0.1:18500/v1/models -Headers @{Authorization="Bearer <key>"}` → `200` + список моделей.
- **Роут `/v1/completions` отсутствует (404)** (проверено 02.12.2026): все запросы и замеры скорости — только через `/v1/chat/completions`.

## 3. Ключ доступа (sk-strata) — где брать (ФАКТ, ГЛАВНОЕ)
- Сервер требует `Authorization: Bearer <api_key>`. Оба endpoint (18500 control и 47831 desktop host) дают **401** при неверном ключе.
- **Ключ ротируется** при перезапуске/`--new-key` — и, что важнее, **на КАЖДОЙ загрузке модели** (см. ниже). Ключ берётся сервером из `--api-key`, `STRATA_API_KEY`, `api_key` в run-config или приватного preset.
- **Где найти актуальный ключ:** открыть `%APPDATA%\Strata\profiles\app-1.json` → поле `source_config` (путь) → в этом JSON поле **`api_key`**. Пример (актуальный на 02.12.2026, но НЕ хранить в репозитории — только путь): `C:\Users\User\.strata\data\native-instances\<uuid>.json`.
- Формат ключа: `sk-strata-...` (генерируется `access.new_key()`), либо hex-строка (как в native-instance).
- После смены ключа: обновить `apiKey` в `kilo.jsonc` (провайдер `3`) и **перезагрузить окно Kilo Code** — запущенная сессия держит провайдер в кэше и продолжит давать `missing or wrong API key` до reload.
- **Приоритет источников ключа:** флаг `--api-key` > env `STRATA_API_KEY` > `api_key` в JSON (server.py:9462 `default=os.environ.get("STRATA_API_KEY","")`, server.py:9591 `raw_key = a.api_key or cfg.get("api_key","")`). Для «вечного ключа»: зафиксировать `api_key` в JSON и НЕ иметь env/флага — тогда JSON выживает при перезапуске launch; env/флаг перебивают JSON при каждом запуске.
- **Ротации при старте нет:** `--new-key` и кнопка — «the only ways to rotate it» (access.py:382); при запуске старый ключ сохраняется через `kept_key()` (cmd.py:442). Ключ принимает csv/JSON-список (http_api.py:212–214).
- **Ротация на КАЖДОЙ загрузке (`loadEngine`) — ФАКТ 02.12.2026:** native `loadEngine` перезаписывает `cfg.api_key = randomBytes(32)` в native-instance и делает новый файл (`native-control.mjs`, `const key=randomBytes(32).toString('hex');cfg.api_key=key`), поэтому при любом переключении модели ключ в native-instance меняется (проверено: циклы reload дали разные ключи `d47d4205…`, `2e311ff9…`). Зафиксировать не удалось: `env STRATA_API_KEY` движок **игнорирует** (serve отвечает по `cfg.api_key`), а `--api-key` в args **ломает старт** (`server_exited`, exit 2 — откачено из бэкапа). **Штатный обход:** шлюз `11510` читает ключ из свежего `native-instances\*.json` на каждый запрос и после каждого переключения синхронизирует `apiKey` провайдера `3` в `kilo.jsonc` (после смены ключа нужен reload окна Kilo).
- **Без ключа:** исключений для 127.0.0.1 НЕТ — `_authorized` сверяет только заголовок (server.py:7522–7532); отключение только глобально: `--no-api-key` или `"api_key": "none"` / `STRATA_API_KEY=none` — «warns once, never refuses» (server.py:9467, http_api.py:223).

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
  - Шлюз `stand_gateway.py` (порт **11510**) с 02.12.2026 заменён автономной программой дома: **`D:\AI\tools\llm_router\`** (класс Г, программа №20, свой git-репо) — единый вход Ollama+OpenAI на 11510, файловый API `api\in|out` (23 команды), Mutual Exclusion «одна тяжёлая модель на дом» с авто-очисткой VRAM (engine/stop → при >4 ГБ за 6 с — kill процесса движка, UI/control не трогать). Рабочая логика шлюза перенесена туда; оригинал — `_pre\stand_gateway.py`.
  - Env: `STRATA_API_KEY`, `STRATA_URL`, `STRATA_ENGINE`, `STRATA_CLOUDFLARED` — какие ключи принимает сервер и как задать «ключ не нужен для localhost».
- **Желаемое поведение (спека):** единый base URL; при запросе модели, которой нет в RAM — загрузка из `D:\AI\Strata\Models`; при нехватке RAM/VRAM — выгрузка LRU; список установленных моделей на лету; единый ключ/без ключа для loopback.
- **Ответы разведки 02.12.2026 (субагенты, цитаты перепроверены главным окном):**
  1. Роутер: ОДИН инстанс = ОДИН движок («One sequence at a time behind a FIFO», server.py:7); поле `model` в запросе не выбирает движок — только сверка имени, чужие имена обслужит загруженный движок («Other names are still served», server.py:4708; `--strict-model` → 404, 4726–4727); load-on-demand по имени нет (404 `model_not_found`), но движок стартует по требованию: `ensure_loaded` «Start the engine if it is not running» (5071), «the next request after an unload starts the engine again» (4436).
  2. Management-API переключения — на control-порту **8791** (`host\server\index.mjs:110` `STRATA_PORT ?? 8791`): POST `/api/runtime/load` (1609), `/api/runtime/<id>/(unload|default)` (1616), `/api/engine/stop` (1690). Порт 18500 — только модельный сервер. CLI без GUI: `strata launch --model` (cmd.py:84–87), `runtime start|stop|cleanup` (cli.py:236/259/266); Python-API `runtime.start()`/`stop()` (runtime.py:622 wait=300, 801 timeout=330). Освобождение VRAM при остановке подтверждено (native-control.mjs:335), на порту модели POST `/unload` «give the GPU back now» (server.py:7991).
  3. Шлюз `stand_gateway.py` (`D:\AI\tools\agent_settings\checks\`, порт **11510**, зафиксирован 02.12.2026; тихий автозапуск: `Startup\stand_gateway.vbs` через `pythonw`): route только по префиксу `strata:`/`cline:` (302–307), upstream strata — 18500; `Authorization` из native-instance JSON; статусы 404/503/429 пробрасываются честно. Автопереключение «как Ollama» — через живой host-API на **47831** (не 8791 — это лишь default `index.mjs:110`; `capabilities.multipleModels: false`): `GET /api/native` (instances/jobs), `POST /api/native/<id>/unload` (index.mjs:1169), `POST /api/native/operations {"kind":"load","model":…}` (native-control.mjs:935, `loadEngine`), затем `strata_low_prio.ps1`. Таблица `MODEL_TO_RUNTIME`: qwen3.8-flash-next-iq2_xs→IQ2_XS, inkling-2-mini.

## 6. Полезные команды
- Живость: `Get-NetTCPConnection -State Listen | ? LocalPort -eq 18500`
- Проверка API: `Invoke-WebRequest http://127.0.0.1:18500/v1/models -Headers @{Authorization="Bearer <key>"}`
- Ключ: прочитать `source_config` из `%APPDATA%\Strata\profiles\app-1.json`, затем `api_key` из него.
- Логи десктопа: `%LOCALAPPDATA%\Strata\logs\desktop-*.log`; лог движка: `%LOCALAPPDATA%\Strata\install\strata-iq2_xs.log`.

## 7. Ограничение ресурсов CPU/GPU (замер 02.12.2026, применено)
- **CPU:** ключа ограничения % загрузки НЕТ — управление числом worker'ов: `--pool-workers N` (default 0 = все физ. ядра), `--pool-affinity all|auto|p-cores`, `--pool-cores LIST` (pinning), `--aux-cpus SET`, `--no-host-worker` (host-поток вне дренирования), `--prefill CHUNK` (потолок пика prefill). На 24 ядрах (285K, гибрид 8P+16E): `--pool-workers 14 --no-host-worker` = дренирование ≤58%, гарантированный запас ≥4 ядер; `--prefill 256` режет пики.
- **GPU:** `--vram-reserve-mib N` — свободный VRAM; hot-изменение POST `/v1/vram` `{"reserve_mib":N}` работает только при opt-in `vram_elastic` (иначе 400; 409 = движок занят). Ключа ограничения % утилизации нет — 98% во время генерации штатны. `flash_attn` — только диагностический `--native-flash-attn-short` (ctx≤256); `gpu_layers`/`ubatch_size` в native-движке нет.
- **UI-профиль:** `ui_resource_profile = "work"` — режим «Оставить запас для моей работы» (`presets.py:105`); autotune считает reserve/RAM-wish обещанием (`autotune.py:716–731`). `"performance"` = full speed.
- **Приоритет процесса:** ключа в движке нет; `BelowNormal` фиксируется скриптом `D:\AI\tools\agent\strata_low_prio.ps1` (адресно по PID, для `strata`/`rustingstrata`). Скрипт применяется к **текущему** PID: после каждого перезапуска Strata PID меняется — скрипт нужно запускать повторно (политика выполнения `.ps1` отключена — выполнять inline или `powershell -ExecutionPolicy Bypass -File`). Повтор 02.12.2026: PID 11376 (старый) vs PID 20200 — фактически был `Normal`, перефиксировано.
- **Применено 02.12.2026** (run-config app-1 → native-instance `eccfe15b-...json`): `work`, `--pool-workers 14`, `--no-host-worker`, `--prefill 256`, `--vram-reserve-mib 1600`; флаги действуют со следующего запуска движка, приоритет уже применён (PID 11376).

## 8. Роутер-витрина 11510 и самодиагностика (03.12.2026)

- **Запуск Strata (канон):** `%LOCALAPPDATA%\Programs\Strata\control\bin\strata.cmd runtime start --profile app-1` (идемпотентно, `--output json` → `state:ready`, `api_url:http://127.0.0.1:18500`). Стоп — `runtime stop --profile app-1`. Штатный автозапуск при логоне — `Startup\strata_serve.vbs` (та же команда).
- **Правило витрины (красный/зелёный):** у каждого провайдера (ollama/llama.cpp/strata) — индикатор (зелёный = живой) + кнопка «Запустить/Остановить» (`server_control`); у каждой модели — «Загрузить/Выгрузить» (`model_switch`/`model_unload`).
- **Самодиагностика:** HTTP `GET /api/self_test?mode=fast` (или `POST /api/self_test {"mode":"full","apply":true}`), команда файлового API `self_test` (`fast`/`full`), панель «Самодиагностика» в витрине `11510`. `fast` — сухой чек-лист без VRAM; `full` — живой тест (только с `apply:true`). Пишущий `full` идёт конвертом Эталона V3: сквозной `trace_id`, `idem_key` для «Ж», ответ — `result XOR error` (`CORE\references\ETALON_V3.md` §3, §5, §7).
- **Открытие (причина простоя, 03.12.2026):** `strata runtime start` падал с `cannot read run config (FileNotFoundError)`, когда `app-1.json.source_config` ссылался на **несуществующий** `native-instances\*.json` (движок ротирует UUID при перезагрузке). Лечение: сверить `source_config` с живым `native-instances\*.json` и переуказать на существующий (бэкап `pre_`), затем `runtime start`.
- **Открытие (роутер `D:\AI\tools\llm_router\`):** `start_server("strata")` указывал на несуществующий `D:\AI\Strata\control\bin\strata.cmd` и никогда не вызывался → роутер бил в мёртвый `18500` (`WinError 10061`). Исправлено: реальный путь + авто-подъём `strata_server_up()`; свежий ключ читается из `native-instances` по `mtime`.
- **Открытие (адаптер API):** `build_api()` в `llm_router_api_adapter.py` обрывался на `provider_edit` (часть регистраций лежала внутри невыполнимого кода) → возвращал `None`, из-за чего витрина `/ui/cmd` и файловый API были мертвы. Исправлено: все регистрации в одном `build_api()` (стало 25 команд).

## 9. Автосвитч моделей, кнопки витрины и Kilo (22.12.2026, проверено через `/ui/cmd`)

- **Главное правило:** автосвитч Strata работает только при живом host-приложении (`47831`). Если app закрыт, роутер теперь сам: останавливает CLI-runtime, занимающий `18500` (`runtime stop --profile <имя>`), запускает `strata-desktop.exe` и ждёт `47831` (`_stop_strata_cli`/`_start_strata_app`). Без host — 404 «model not loaded; currently serving …».
- **Маппинг имён (ФАКТ):** host оперирует id из `installed.models[].model`, а клиенты шлют `model_name`; `qwen3.8-flash-next-iq2_xs` → `iq2_xs`, `qwen4-35b-a3b-ud-q4_k_xl` → одноимённый id. `ensure_strata_loaded()` резолвит имя и только потом `load`; параллельные операции дают 409 — нужен ретрай/ожидание running-job.
- **Кнопки `/ui/cmd` (проверено):**
  - `server_control {provider:"strata",action:"server_start"}` — host-путь: `ensure_strata_loaded` (30 с до ready); `server_stop` — выгрузка host-инстансов (`/api/native/instances/<id>/unload`), fallback `/unload`.
  - `model_switch {provider:"strata",model:"<clean model>",apply:true}` — РАНЬШЕ только менял маршрут; теперь после правки адаптера реально грузит (qwen3.8 27 с, qwen4 34–37 с). Пишущая: сквозной `trace_id` + `idem_key` для «Ж», ответ — `result XOR error` (`CORE\references\ETALON_V3.md` §3, §5, §7).
  - `model_unload {model:"...",apply:true}` — через `route_provider` + host-инстанс; исторически `ok:false` → в конверте V3 это `error{code,message,data}` (`CORE\references\ETALON_V3.md` §3); пишущая — сквозной `trace_id` + `idem_key` для «Ж» (§5, §7).
  - `model_switch`/`memory_free` — async (`task` + `cmd_status`), остальные синхронны.
- **Выгрузка движка:** endpoint — `POST /unload` (JSON + заголовок `Origin`), НЕ `/api/engine/stop` (404). Загрузка — `POST /load`. `runtime start` при живом runtime даёт rc=6 «live managed runtime»; fallback — `runtime stop` + `runtime start --wait`.
- **Список моделей витрины:** дополняется установленными из host `/api/native` (`installed.models`), поэтому в активации видны qwen3.8, qwen4, inkling, а не только загруженная.
- **Kilo Code:** провайдер `3` смотрит на `http://127.0.0.1:11510/v1`; ключи моделей в `kilo.jsonc` НЕ должны содержать двоеточие (`"strata:qwen4-…"` вызывал ошибку «parameter … exists and has the correct type»). Правильные ключи: `qwen3.8-flash-next-iq2_xs`, `qwen4-35b-a3b-ud-q4_k_xl`; отображаемое имя может оставаться с `strata:`. После правки конфига окно Kilo нужно перезагрузить.
- **Драфтеры (ФАКТ):** host-конфиг qwen4 запускает `--draft dflash2 --draft-model D:\AI\Strata\dflash2\qwen4-…pack --spec 6`; DFlash2 ограничивает модель одним запросом. У qwen3.8 host тоже выбрал DFlash2 (паки `qwen3.8-flash-next-dflash2*.pack` уже были). Замеры: qwen4 114–124 ток/с, qwen3.8 89–94.
- **Бэкапы правок 22.12.2026:** `llm_router.py.bak_20261222_0816/0833`, `llm_router_api_adapter.py.bak_20261222_0821`, `kilo.jsonc.bak_20261222_0835`, app-конфиг qwen4 `.bak_20261221_2028`.
