---
name: crash_unwired_command
system: CRASH
description: Use when: команда объявлена в tool.json commands, но у неё нет хендлера в build_api().schema() — мост «на бумаге», а не в коде
when: unwired, command-without-handler, tool.json, commands, build_api, api_adapter, bridge
date: 09.12.2026
executor: Kilo
task: V227 (Закон №7, Четыре Моста)
---

ОШИБКА (дословно, для grep):
`API: нет хендлеров для settings:get, settings:set, result` (D:\AI\tools\agent\dev\bridge_check.py)

СИМПТОМ:
`tool.json → commands` объявляет команды, но в адаптере (`*_api_adapter.py::build_api()` →
`api.schema()`) этих хендлеров нет. Команда «есть в контракте», но вызов через файловый API/Агента
падает/молчит. Прецедент 09.12.2026: `cmnm_scan` и `dup_scan` объявляли `settings:get`, `settings:set`,
`result`, тогда как адаптер регистрирует `settings_get`, `settings_set` (без `result`).

ПРИЧИНА:
Контракт `tool.json` и реализация адаптера разъехались (переименование/удаление хендлера без правки
`commands`). Мост описан, но не связан с кодом — «объявлено ≠ работает».

ПРОФИЛАКТИКА:
1. Единая машинная проверка перед релизом: `python D:\AI\tools\agent\dev\bridge_check.py` — для каждой
   команды из `commands` обязан быть хендлер в `build_api().schema()`; exit 1 = блокер.
2. Гейт вшит в `make_version_json.py` (сборка отменяется) и в `pre-push` хук `D:\AI\tools`.
3. Матрица покрытия `prog_bridge_matrix` — сверять CLI/API/HTTP/UI по программам.
4. Правило: меняешь хендлер в адаптере — в том же коммите правишь `tool.json → commands` (и README).
ПОВТОРЫ: 1
