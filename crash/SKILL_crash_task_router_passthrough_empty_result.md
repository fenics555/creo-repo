---
name: task_router_passthrough_empty_result
system: CRASH
description: Use when: субагент в `task` завершается `completed`, но `task_result` пуст при малой порции — баг passthrough инструментов у llm_router.
when: task, subagent, empty task_result, router, llm_router, passthrough, tool_calls, tools
date: 04.12.2026
executor: Kilo
task: FENnotKVN, этап 1 (диагностика после перезагрузки)
ОШИБКА (дословно, для grep):
task_result пуст при state=completed (порция ~5 строк, не перевод)
СИМПТОМ: субагент стартует и завершается `completed`, но возвращает пустой `task_result`; прямой вызов Strata (127.0.0.1:18500, /v1/chat/completions) с tools даёт валидные tool_calls, а через роутер — пусто.
ПРИЧИНА: ФАКТ — баг tool-passthrough у llm_router (диагностика 03.12, нога ses_dc291195bffe60TKrY9hvgAHod); ПРЕДПОЛОЖЕНИЕ — ответ саб-цикла через роутер не несёт результаты инструментов.
ПРОФИЛАКТИКА:
1. Перед делегированием — сверить живой health/passthrough роутера (`/v1/models`; `/api/self_test` GET — отдельный известный баг, виснет ~10 с); не подтверждён — Solo-Chunked в главном окне.
2. Пустой `task_result` — не повторять тот же вызов (§4.7), идти по §2.5 оркестрации; REVIVE в том же ходе, фиксация следующим.
3. Порция ≤100 строк + проверка непустоты ответа.
ПОВТОРЫ: 1
Связан с `SKILL_crash_task-localmodel-empty-output` (похож, но не дословно: там причина — порция перевода >~150 строк; здесь — passthrough при малой порции).
