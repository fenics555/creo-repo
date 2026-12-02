---
name: crash_task-localmodel-empty-output
system: CRASH
description: Use when: локальный субагент (Qwen 3.8) в task завершается completed, но task_result пуст при большом выводе
when: task, subagent, empty, empty-result, task_result-empty, local-model, qwen, output-limit, batch
date: 02.12.2026
executor: Kilo
task: Russification Y:\Стороннее КД — dry-run переименования папок
ОШИБКА (дословно, для grep):
<task ... state="completed"><task_result>\n\n</task_result> — пустой task_result при порции перевода >~150 строк
СИМПТОМ: Локальный субагент `task` (model `strata:qwen3.8-flash-next-iq2_xs`, provider 3) завершается `state=completed`, но `task_result` пуст. Возникло дважды подряд: порция ≈370 имён (4 папки) и ≈129 имён (2 папки). Порции ≤ ~150 строк (101 и ~150 строк) отрабатывали нормально.
ПРИЧИНА: гипотеза — исчерпание пределов вывода / нестабильность локальной модели при длинном ответе (много строк с полными путями).
ПРОФИЛАКТИКА:
1. Порция вывода субагента ≤ ~100 строк; минимальный формат строки (`ID | перевод`), без длинных путей в ответе.
2. Перечисление объектов делает ГЛАВНОЕ ОКНО скриптом; субагент получает только имена и возвращает только переводы.
3. Проверять непустоту `task_result`; пусто → НЕ повторять тот же вызов, а сменить метод (п. 2).
ПОВТОРЫ: 2
