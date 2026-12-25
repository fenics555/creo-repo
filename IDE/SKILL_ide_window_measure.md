---
name: ide_window_measure
system: IDE-агенты
description: Use when: замер заполнения окна ноги любой IDE-среды. ЕДИНСТВЕННАЯ точка формулы замера для ветки IDE\ (Cline — .cline\sessions + globalState.json, Kilo Code — kilo.db mode=ro).
when: замер окна, inputTokens, contextWindow, num_ctx, kilo.db, step-finish, MAX_CTX, заполнение окна, футер окно
priority: high
date: 08.12.2026
executor: Kilo
---

# ЗАМЕР ОКНА НОГИ — единая точка (ветка IDE)

## 1. Cline
- История сессии: `%USERPROFILE%\.cline\data\sessions\<id>\<id>.messages.json` (живые сессии без `api_conversation_history.json` — fallback на `.messages.json`).
- MAX окна: `%USERPROFILE%\.cline\data\globalState.json` → `actModeOpenAiModelInfo.contextWindow`; для `provider=ollama` — контекст модели (`/api/ps` → `context_length`), `DEFAULT_MAX_CTX = 131072` — только крайний fallback.
- Формула: заполнение = `metrics.inputTokens` последнего ответа ассистента; `% = inputTokens / contextWindow`.
- Запрет: `session.json → usage` — кумулятивная сумма, не текущее окно.

## 2. Kilo Code
- База: `%USERPROFILE%\.local\share\kilo\kilo.db`, строго `mode=ro` (write запрещён; прямое право `ro`-чтения — у сторожа), последний `step-finish` своей сессии.
- **Канал `ses_` (консилиум 25 раундов, 10.12.2026; env-канал — слово владельца 22.12.2026):** первичный — env `KILO_SESSION_ID` (свой id, `OK_FROM_ENV`; env пуст/непостоянен — не выдавать `est`); затем вывод инструмента (`board_read` self → `OK_FROM_BOARD`); иначе реестр сторожа `D:\AI\tmp\log\urn\cline\sessions_registry.json` → `OK_FROM_REGISTRY`; иное → `AMBIGUOUS_KEY` / `KEY_ABSENT` / `UNKNOWN` + `NO_COMMAND` + тревога `[ЗАЩИТА BLIND]` (стоп ноги на 25 вызовах — `blind_stop`). Запрещён глобальный выбор «последней» по `ORDER BY time_created DESC` и по `time_updated DESC` (`.clinerules` §1.7): `time_updated` цепляет соседнее окно — доказано прогоном `noga.py` (чужая сессия 283% вместо своей 33.9%). `ses_` держим в футере `[НОГА: … | ses_…]`; замеры — строго по сохранённому `session_id`; доступ к строке — по индексу (дом имени индекса — программа `loop_watch.py`, здесь только метод). Канонизация ключа: маяк `[START: …]` исключён, ключ по строке `ТЕМА:` или хешу содержимого после маяка (`config/key_rule.json`, исполнитель — `guards.canonize_key`).
- Формула: `% = (tokens.input + tokens.cache.read) / limit.context` строго по последнему `step-finish` своей сессии; знаменатель — `step.limit.context` при наличии → `limit` из `kilo.jsonc` → fallback `KILO_LIMIT_DEFAULT = 262144`. **Запрещён кумулятив `session.tokens_*`** (даёт абсурдные проценты: 20547%, 212178% на живых данных 10.12.2026).
- **Точный путь хранения (проверено на диске 10.12.2026):** `%USERPROFILE%\.local\share\kilo\kilo.db` — единая база для CLI и расширения VS Code (таблицы `session`, `part`; `part.data` JSON с `step-finish`). **Замер берётся ТОЛЬКО из таблицы `part`** (`WHERE session_id=? AND json_extract(data,'$.type')='step-finish'`, по индексу `part_session_step_finish_idx`); в таблице `message` step-finish нет — запрос к `message` даёт ложный `KEY_ABSENT` (проверено 18.12.2026: main-сессия 53.1% по part против «KEY_ABSENT» по message). Дом имени индекса — программа (`loop_watch.py`); скилл описывает только метод: чтение по индексу «сегмент+тип» без названия индекса. VS Code `globalStorage\kilocode.kilo-code` — папка пуста, чат-данных нет; в ItemTable (`%APPDATA%\Code\User\globalStorage\state.vscdb`) ключ `kilocode.kilo-code` содержит только настройки (`modelUsage` — счётчики вызовов по моделям, `variantSelections`, `taskCleanup`, `recentModels`) — токенов нет, окно по ним НЕ мерится.
- Свежая структура `step-finish` JSON (10.12.2026): ключи `cost, metrics, reason, snapshot, time, tokens, type`; `tokens` = `input, output, reasoning, total, cache.{read, write}`; `limit.context` в живой строке отсутствует → знаменатель по `kilo.jsonc` или fallback 262144.

## 3. Пороги
Zones 45/78/82/85% — дом шкалы и футера: `IDE\SKILL_ide_noga_health.md` §2.1, числа — только `D:\AI\tools\session_manager\config\key_rule.json` (78 подготовка, 82 критический порог автоэстафеты `auto_handover.py`, 85 жёсткий стоп сторожа, 88 — внутреннее автосжатие Kilo; запас до стопа 3%). Здесь — только формула, шкалу не дублировать.

Свежесть: файлы сессии/БД обновляются каждый ход — перечитывать перед утверждением (`.clinerules` §3.2).

- Если `noga.py` отвечает `src=registry_single`, а `board_read self` недоступен, статус — `OK_FROM_REGISTRY`; нельзя подставлять target-session эстафеты вместо текущей Kilo-сессии без fresh `board_read`/`kilo.db`.
- 19.12.2026 живой замер эстафеты: `session=ses_d755b4f02ffe4yAKRT1kimN5GF`, `pct=17.8`, `status=OK_FROM_REGISTRY`; это замер сторожевого реестра, а не доказательство текущей Kilo-сессии.
