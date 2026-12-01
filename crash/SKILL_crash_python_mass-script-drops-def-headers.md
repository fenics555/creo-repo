---
name: python_mass-script-drops-def-headers
system: CRASH
description: Use when: массовый скрипт правки по def-блокам пишет только тело функции, теряя строку def — файл падает с IndentationError на первой функции.
when: mass script, def header, IndentationError, dry-run pairs, reindent, block rewrite
date: 01.12.2026
executor: Kilo
task: PLM Reader P0-в (try/finally утечки SQLite)
ОШИБКА (дословно, для grep):
Sorry: IndentationError: unexpected indent (plm_queries.py, line 19)
СИМПТОМ: после применения массовки все def-заголовки исчезли, py_compile падает на первой функции.
ПРИЧИНА: скрипт-преобразователь при переходе def-блока делал `i = j` (перескок заголовка) и писал в результат только block, без `out.append(line)` заголовка. Сухой прогон проверял пары замен, но не полный вывод файла.
ПРОФИЛАКТИКА:
1. В массовых скриптах по блокам заголовок (def/class) обязан попадать в out до блока; после блока сверять число строк и число заголовков с оригиналом (счётчики).
2.Dry-run (§4.9) — печатать не только пары, но и полный результат одной функции; перед --write прогон `py_compile` на干-результате в памяти (compile()).
3. До массовки — git baseline + `git diff --stat` после; восстановление только `git checkout -- <файлы>`.
ПОВТОРЫ: 1
