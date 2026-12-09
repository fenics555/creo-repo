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
- База: `C:\Users\User\.local\share\kilo\kilo.db`, строго `mode=ro` (write запрещён), корневая сессия (`parent_id IS NULL`), последний `step-finish`.
- Формула: `% = (tokens.input + tokens.cache.read) / limit.context`; знаменатель — `limit` из `kilo.jsonc` (fallback `KILO_LIMIT_DEFAULT = 262144`).

## 3. Пороги
Zones 45/70/80% — дом шкалы и футера: `IDE\SKILL_ide_noga_health.md` §2.1 (downshift ≥70%, стоп >80% или 1-е сжатие). Здесь — только формула, шкалу не дублировать.

Свежесть: файлы сессии/БД обновляются каждый ход — перечитывать перед утверждением (`.clinerules` §3.2).
