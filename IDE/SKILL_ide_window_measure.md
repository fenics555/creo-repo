---
name: window-measure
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
- База: `%USERPROFILE%\.local\share\kilo\kilo.db`, строго `mode=ro` (write запрещён), корневая сессия (`parent_id IS NULL`), последний `step-finish`.
- **Селект своей сессии (утверждено владельцем 10.12.2026):** первый шаг в новом окне — найти свою корневую сессию (`parent_id IS NULL`) по `time_created DESC` (или по уникальной строке стартового промпта в `part`); сохранить `ses_...` в футере `[НОГА: ... | ses_...]`; все последующие замеры — строго по сохранённому `session_id`, через индекс `part_session_step_finish_idx`. **Запрещён глобальный выбор по `ORDER BY time_updated DESC`** (штамп обновляется только по окончании хода и цепляет соседнее окно — доказано 10.12.2026, прогон `noga.py`: поймана чужая сессия 283% вместо своей 33.9%).
- Формула: `% = (tokens.input + tokens.cache.read) / limit.context` строго по последнему `step-finish` своей сессии; знаменатель — `step.limit.context` при наличии → `limit` из `kilo.jsonc` → fallback `KILO_LIMIT_DEFAULT = 262144`. **Запрещён кумулятив `session.tokens_*`** (даёт абсурдные проценты: 20547%, 212178% на живых данных 10.12.2026).
- **Точный путь хранения (проверено на диске 10.12.2026):** `%USERPROFILE%\.local\share\kilo\kilo.db` — единая база для CLI и расширения VS Code (таблицы `session`, `part`; `part.data` JSON с `step-finish`; индекс `part_session_step_finish_idx`). VS Code `globalStorage\kilocode.kilo-code` — папка пуста, чат-данных нет; в ItemTable (`%APPDATA%\Code\User\globalStorage\state.vscdb`) ключ `kilocode.kilo-code` содержит только настройки (`modelUsage` — счётчики вызовов по моделям, `variantSelections`, `taskCleanup`, `recentModels`) — токенов нет, окно по ним НЕ мерится.
- Свежая структура `step-finish` JSON (10.12.2026): ключи `cost, metrics, reason, snapshot, time, tokens, type`; `tokens` = `input, output, reasoning, total, cache.{read, write}`; `limit.context` в живой строке отсутствует → знаменатель по `kilo.jsonc` или fallback 262144.

## 3. Пороги
Zones 45/70/80% — дом шкалы и футера: `IDE\SKILL_ide_noga_health.md` §2.1 (downshift ≥70%, стоп >80% или 1-е сжатие). Здесь — только формула, шкалу не дублировать.

Свежесть: файлы сессии/БД обновляются каждый ход — перечитывать перед утверждением (`.clinerules` §3.2).
