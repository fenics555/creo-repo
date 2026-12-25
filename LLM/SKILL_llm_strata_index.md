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
## Оглавление
- §1 [reference-лист](references/strata_registry.md#что-это-и-где-лежит)
- §2 [факт подключения](references/strata_registry.md#факт-подключения-kilocline)
- §3 правила здесь; [полные формулировки](references/strata_registry.md#правила-ключа-полные-формулировки), [факты](references/strata_registry.md#факты-ключа), [формат](references/strata_registry.md#формат-ключа)
- §4 правило здесь; [список](references/strata_registry.md#уже-решённые-вопросы)
- §5 [полная цель](references/strata_registry.md#полная-цель-и-где-смотреть-код), вопросы [справочник](references/strata_registry.md#вопросы-разведки-и-спека-02122026), [ответы](references/strata_registry.md#ответы-разведки-02122026)
- §6 [команды](references/strata_registry.md#полезные-команды)
- §7 закон здесь (кратко); [полные формулировки](references/strata_registry.md#закон-cpugpu-полные-формулировки), [применено](references/strata_registry.md#применённые-настройки-02122026)
- §8 правила здесь (кратко); [полные формулировки](references/strata_registry.md#полные-правила-витрины-и-самодиагностики), [причины](references/strata_registry.md#открытие-причины-03122026)
- §9 правила здесь (кратко); [полные формулировки](references/strata_registry.md#полные-правила-автосвитча), [кнопки](references/strata_registry.md#кнопки-uicmd-проверено), [маппинг](references/strata_registry.md#маппинг-имён-факт), [факт-лист](references/strata_registry.md#драфтеры-и-бэкапы)

## 1. Что это и где лежит (ФАКТ)
- Справочный листинг путей, профилей и модели по умолчанию — см. [references/strata_registry.md](references/strata_registry.md#что-это-и-где-лежит).

## 2. Подключение клиента (Kilo Code / Cline) (ФАКТ)
- **Правило:** клиент подключается по провайдеру `"3"` в `kilo.jsonc`, `subagent_model` на `3/qwen3.8-flash-next-iq2_xs` обязателен, `/v1/completions` нет (404) — запросы и замеры только через `/v1/chat/completions`. Точный листинг конфига, порт и проверка живости — см. [references/strata_registry.md](references/strata_registry.md#факт-подключения-kilocline).

## 3. Ключ доступа (sk-strata) — где брать (ФАКТ, ГЛАВНОЕ)
- **Правило (кратко):** нужен `Authorization: Bearer <api_key>` — при неверном **401** на обоих endpoint; ключ ротируется при перезапуске/`--new-key` и на КАЖДОЙ загрузке модели; актуальный ключ — из `source_config` (путь) → `api_key`; после смены — обновить `apiKey` в `kilo.jsonc` (провайдер `3`) и перезагрузить окно Kilo Code. Полные формулировки: [reference](references/strata_registry.md#правила-ключа-полные-формулировки); факты проверок: [reference](references/strata_registry.md#факты-ключа); формат: [reference](references/strata_registry.md#формат-ключа).

## 4. Уже решённые вопросы (проверено)
3. **Субагенты Kilo не идут на Qwen** → задать `subagent_model = 3/qwen3.8-flash-next-iq2_xs` (и/или передавать `provider:"3"`).
- Остальной список (диагностика) — справочный листинг: см. [references/strata_registry.md](references/strata_registry.md#уже-решённые-вопросы).

## 5. Что ИЗУЧИТЬ: сделать Strata «как Ollama» (автоподгрузка/смена модели на лету)
- **Правило (кратко):** единый endpoint для всех клиентов; сервер сам грузит/выгружает модели. Полная цель и «где смотреть код»: [reference](references/strata_registry.md#полная-цель-и-где-смотреть-код); вопросы и спека: [reference](references/strata_registry.md#вопросы-разведки-и-спека-02122026); ответы: [reference](references/strata_registry.md#ответы-разведки-02122026).

## 6. Полезные команды
- Справочный листинг команд проверки живости/API/ключа/логов — см. [references/strata_registry.md](references/strata_registry.md#полезные-команды).

## 7. Ограничение ресурсов CPU/GPU (замер 02.12.2026, применено)
- **Закон здесь (кратко):** CPU — ключа ограничения % НЕТ, управление worker'ами (`--pool-workers`, `--pool-affinity`, `--pool-cores`, `--aux-cpus`, `--no-host-worker`, `--prefill`); GPU — `--vram-reserve-mib`, hot POST `/v1/vram` только при opt-in `vram_elastic`; UI-профиль `work` — «Оставить запас для моей работы»; приоритет `BelowNormal` — `D:\AI\tools\agent\strata_low_prio.ps1` адресно по PID, после перезапуска заново. Полные формулировки (цифры замера): [reference](references/strata_registry.md#закон-cpugpu-полные-формулировки); применённое 02.12.2026: [reference](references/strata_registry.md#применённые-настройки-02122026).

## 8. Роутер-витрина 11510 и самодиагностика (03.12.2026)

- **Правила здесь (кратко):** запуск — `runtime start --profile app-1` (стоп — `runtime stop --profile app-1`, автозапуск `Startup\strata_serve.vbs`); витрина 11510 — индикатор + кнопки по провайдерам (`server_control`) и моделям (`model_switch`/`model_unload`); самодиагностика `self_test`: `fast` — сухой чек-лист, `full` — живой только с `apply:true`, по конверту Эталона V3. Полные формулировки: [reference](references/strata_registry.md#полные-правила-витрины-и-самодиагностики); причины открытия: [reference](references/strata_registry.md#открытие-причины-03122026).

## 9. Автосвитч моделей, кнопки витрины и Kilo (22.12.2026, проверено через `/ui/cmd`)

- **Главное правило:** автосвитч Strata работает только при живом host-приложении (`47831`). Если app закрыт, роутер теперь сам: останавливает CLI-runtime, занимающий `18500` (`runtime stop --profile <имя>`), запускает `strata-desktop.exe` и ждёт `47831` (`_stop_strata_cli`/`_start_strata_app`). Без host — 404 «model not loaded; currently serving …».
- **Маппинг имён:** резолвинг имени перед `load` (`ensure_strata_loaded`); параллельные операции — 409, ретрай/ожидание running-job. Факт-маппинг имён — см. [references/strata_registry.md](references/strata_registry.md#маппинг-имён-факт).
- Кнопки `/ui/cmd` (проверено): `server_control`, `model_switch`, `model_unload` (пишущие — по Эталону V3), async-набор — справочный листинг: см. [references/strata_registry.md](references/strata_registry.md#кнопки-uicmd-проверено).
- **Выгрузка движка:** endpoint — `POST /unload` (JSON + заголовок `Origin`), НЕ `/api/engine/stop` (404). Загрузка — `POST /load`. `runtime start` при живом runtime даёт rc=6 «live managed runtime»; fallback — `runtime stop` + `runtime start --wait`.
- Справочный факт-лист: список витрины, драфтеры (замеры), бэкапы правок — см. [references/strata_registry.md](references/strata_registry.md#драфтеры-и-бэкапы).
- **Kilo Code:** провайдер `3` смотрит на `http://127.0.0.1:11510/v1`; ключи моделей в `kilo.jsonc` НЕ должны содержать двоеточие (`"strata:qwen4-…"` вызывал ошибку «parameter … exists and has the correct type»). Правильные ключи: `qwen3.8-flash-next-iq2_xs`, `qwen4-35b-a3b-ud-q4_k_xl`; отображаемое имя может оставаться с `strata:`. После правки конфига окно Kilo нужно перезагрузить.
