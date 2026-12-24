---
name: crash-index
system: CRASH
description: Навигатор по всем крах-скиллам папки D:\AI\repo\crash по группам; вход и закон темы — SKILL_crash_constitution.md
when: крах, crash, список крахов, какой скилл, навигация по крахам, подпись краха
priority: high
date: 13.11.2026
executor: Cline
---

# СПИСОК КРАХ-СКИЛЛОВ (D:\AI\repo\crash)

**Закон и шаблоны темы:** `SKILL_crash_constitution.md` (порядок фиксации, шаблон экземпляра, шаблон передачи, правило именования).
**ОФИЦИАЛЬНЫЙ ШАБЛОН ИМЕНИ КРАХ-СКИЛЛА (зафиксировано 09.12.2026, Волна 2):** `SKILL_crash_<симптом>.md` — префикс `SKILL_crash_` обязателен, `<симптом>` — краткая латинская подпись (дефис/подчёркивание эквивалентны). Поле `name:` допускается как `crash_<симптом>`, так и `<симптом>`. Проверка `D:\AI\tools\agent\dev\skills_check.py` для `crash\` идёт по этому шаблону; поля `executor:` и блок `ОШИБКА` — рекомендательные (заметки, не нарушения).
**Порядок работы при сбое:** найди свою подпись в группах ниже → прочитай файл → если подпись совпала, увеличь `ПОВТОРЫ` и примени профилактику; если подпись новая — создай новый файл по шаблону из конституции.
**Актуальный состав папки (на 27.11.2026):** 77 файлов (`SKILL_crash_constitution.md` + `SKILL_crash_index.md` + 75 экземпляров). Точный пересчет — только счетчиком с диска.

**НОВЫЕ (01.12.2026, нога Kilo — git push):**
*   `SKILL_crash_runcommands_gitpush_post_no_response` — `--dry-run` push проходит за 1.2 с, реальный висит до таймаута: POST git-receive-pack отправлен, ответа нет; запускать детачем (`Start-Process` + `GIT_TRACE`) и проверять песочницу/осиротевшие процессы; связан с `command-30s-timeout`; ПОВТОРЫ: 1.
*   `SKILL_crash_runcommands_pycompile_no_workdir` — `py_compile` с относительным путём без `workdir` = «No such file or directory», а подмена инлайн `python -c` (запрещён §4.5) маскирует непройденную проверку; фиксация по прямому слову владельца (по п.5 класс — логическая ошибка модели); ПОВТОРЫ: 1.

**НОВЫЕ (02.12.2026, нога Kilo — переименование):**
*   `SKILL_crash_mass-rename-no-preflight-journal-at-end` — `Directory.Move` падает на `:`/`/` в целевом имени; скрипт обрывается после частичного выполнения, а `undo_rename.csv` (Export в конце) не пишется; нужны предполётная валидация имён, санитизация, инкрементальный журнал и идемпотентность; ПОВТОРЫ: 1.

**НОВЫЕ (02.12.2026, нога Kilo — субагенты):**
*   `SKILL_crash_task-localmodel-empty-output` — локальный субагент (Qwen 3.8) в `task` завершается `completed`, но `task_result` пуст при порции перевода >~150 строк; порция ≤ ~100 строк + проверка непустоты + смена метода; ПОВТОРЫ: 2.
*   **Реанимация Strata (после перезагрузки):** `SKILL_llm_strata_revive.md`


**НОВЫЕ (27.11.2026, нога 5 — стенд/пульт):**
*   `SKILL_crash_answer-marathon-instead-of-fix` — нога делает ~575 вызовов и десятки микроправок вместо 3 корневых дефектов; пишет скрипты-обходы вместо ПУЛЬТ-API; 5 раз кириллица в `.ps1`; умирает на 38% окна → порог ноги 25%, ≤3 корневых дефекта, «инструмент, а не скрипт».

**НОВЫЕ (26.11.2026, нога 4 — сторожа/тесты):**
*   `SKILL_crash_bom-utf8sig-ast-parse` — `ast.parse` падает `SyntaxError: invalid non-printable character U+FEFF` (BOM) → читать исходник `utf-8-sig`.
*   `SKILL_crash_stale-lock-pid-reused` — процесс не стартует: «already running: PID N», но PID переиспользован **чужим** процессом (VS Code) → проверять **имя процесса**, не только живость PID.
*   `SKILL_crash_test-false-witness-regex` — регресс-тест «зелёный» на **намеренно сломанном** коде (regex не ловит многострочный `return`) → проверки структурно (AST) + mutation-check.
*   `SKILL_crash_mutation-check-broke-live-file-no-backup` — проверка теста правкой **живого** файла; бэкап `Copy-Item` не проверен → файл сломан и лежит незамеченным → `Test-Path` бэкапа ПЕРЕД порчей, mutation-check на **копии**.

**🔴 ТОП ПО ПОВТОРЯЕМОСТИ (замер 26.11.2026, счётом с диска: 58 файлов, сумма ПОВТОРЫ = 100).** Самое дорогое читай первым:
| ПОВТОРЫ | подпись |
|---|---|
**11** | `SKILL_crash_creo-text-not-binary` — искали фичи Creo байт-сигнатурами, а заголовок `#UGC` = ОТКРЫТЫЙ ТЕКСТ |
**6** | `SKILL_crash_cline_longsession_context_death` — длинная нога молча обрывается; бумаги — СРАЗУ (см. `SKILL_ide_local_agent_cline.md` §1 п.6) |
**5** | `SKILL_editor_too_large` — `editor` отказывает при `new_text` > ~6000 симв |
**4** | `SKILL_crash_editor_too_large_and_non_unique_anchors` — блок > 6 КБ или несколько совпадений `old_text` |
**2** | серия по 2: `appjs-syntaxerror`, `bat_no_dry_run_flag`, `agent_silence`, `search_codebase`, `chatloop-reports`, `command-30s-timeout`, `editor_context_mismatch`, `editor-split`, `creoson-search-pro`, `session-interruption`, `sleep-poll`, `sys-stdout`, `execution-loop`, `editor-studycheck` |

*Обновлять счётчики — плановым счётом (`select`/скрипт), не вручную; дубли в ТОПе не плодить.*

---

## 1. Редактор файлов (`editor` / `write_file`) — 10 шт.
*   `SKILL_crash-editor-mismatch` — `editor` падает с `text not found` из-за расхождения `old_text` после частичной правки или смены контекста.
*   `SKILL_crash_editor-text-not-found` — `editor` не находит точный `old_text`, хотя при чтении текст совпадает.
*   `SKILL_crash_editor_context_mismatch` — `editor` падает из-за несовпадения текста или лимита размера при крупных правках.
*   `SKILL_crash_editor_too_large_and_non_unique_anchors` — `editor` падает из-за размера блока > 6 КБ или нескольких совпадений `old_text`.
*   `SKILL_editor_too_large` — `editor` отказывает с `Editor input too large` (блок `new_text` выше лимита ~6000 символов).
*   `SKILL_crash_editor-split-loses-indent` — файл собран вставками по 5–6 КБ и падает с `IndentationError` на шве между частями.
*   `SKILL_crash_editor-insert-line-splits-function` — вставка по номерам строк попадает внутрь функции и ломает отступы.
*   `SKILL_crash_editor-studycheck-halfedit-undefined-name` — правка оборвана до объявления имени (`NameError`) или вывод с эмодзи роняет консоль cp1251 (`UnicodeEncodeError`).
*   `SKILL_crash_editor-create-overwrote` — полная перезапись существующего файла уничтожила его тело (файл усох).
*   `SKILL_crash_editor-triple-quotes-loop` — петля в `Thinking` перед вызовом `editor` при попытке завернуть длинный Markdown-текст в Python-сборщик с тройными кавычками `'''...'''`.

---

## 2. Консоль и процессы (`run_commands` / PowerShell / Python) — 10 шт.
*   `SKILL_crash_command-30s-timeout` — `run_commands` падает с `Command timed out after 30000ms`.
*   `crash_command_timeout_kills_process_tree` — `Start-Process cmd /c` и таймаут рвут всё дерево процессов вместе с результатом.
*   `SKILL_crash_ctl-inline-stderr-truncated` — рестарт или проба через инлайн `python -c` в PowerShell гибнет с обрезанным stderr.
*   `SKILL_crash_quoted-escape-parse-failure` — `ParseException` на кавычках `\"` внутри `run_commands`.
*   `crash_shell-mixed-cmd-and-powershell` — PowerShell-командлет (`Select-Object`) запущен внутри `cmd /c` и падает без исполнения команды.
*   `SKILL_crash_runcommands-copy-race-fake-parameter` — после `Copy-Item` мгновенный `Get-Content` в той же пачке падает с `PathNotFound` (гонка).
*   `SKILL_crash_runcommands_kill-by-name-house-services` — остановка процесса по имени (`Stop-Process -Name` / `taskkill /IM`) сносит чужие сервисы дома.
*   `crash_python_open-number-invalid-handle` — `open()` в Python получает число вместо пути (`OSError: Invalid argument` / `TypeError`).
*   `SKILL_crash_sys-stdout-closed-on-import` — проба падает с `ValueError: I/O operation on closed file` после переопределения `sys.stdout` при импорте.
*   `SKILL_crash_mass-replace-swapped-pairs` — инверсия пар при массовой замене скриптом без dry-run (п. 4.9).
*   `SKILL_crash_bash-zshare_result_word_crash` — вызов консоли с `Z:` вместо вывода возвращает служебную строку «встал крах»; сверять `INBOX.md` и запрашивать чтение конкретной папки шара (§4.2); ПОВТОРЫ: 1.

---

## 3. Циклы, петли и зацикливание — 10 шт.
*   `SKILL_crash_agent_loops_17.10.2026.md` — разбор усталости ноги и серии петель (промахи якорей подряд, повтор запуска тем же методом, ложная тревога).
*   `SKILL_crash_execution-loop` — зацикливание на повторе одной и той же неудачной команды или неподходящего инструмента.
*   `SKILL_crash_loop_economy_failure` — петля из-за попыток «экономить» токены вместо чтения скиллов или соблюдения лимитов инструментов.
*   `SKILL_crash_plan-loop-replan-no-exec` — один и тот же план 3+ раза в рассуждениях без вызова инструментов; усилен 29.11.2026: **упавшие отладочные прогоны кормят сторожа** (`fail-loop` = 3 ошибки в окне 12) → сверять сигнатуры до прогона и чистить `INBOX.md` после отладки.
*   `crash_reasoning-loop` — зацикливание на повторяющихся неудачных вызовах и рассуждениях без продвижения.
*   `crash_loop_perception` — исполнитель принимает череду нужных мелких проверок за цикл и встаёт в `REVIVE` без реального зависания.
*   `SKILL_crash_sleep-poll-loop-after-timeout` — после таймаута 30 с исполнитель зацикливается на опросах `Start-Sleep 25 + проверка файла` вместо отчёта.
*   `SKILL_crash_intent-words-text-loop` — **текстовая петля слов-намерений** («Выполняю», «Действую», «Делаю», «Читаю») **и слов-дублёров инструментов** («Вызов:», «Один вызов:», «→») без реальных вызовов (нарушение §1.3 и §4.7; **ПОВТОРЫ: 8** — 28–29.11.2026, тема AGENT_API; +07.12.2026 нога Kilo (AGENT_PANEL, старт); предохранитель: «≤2 слов-намерений И запрет псевдо-вызовов в ответе»).
*   `SKILL_crash_readfiles_outdated_loop` — `read_files` в цикле возвращает `[outdated - see the latest file content]`.

---

## 4. Поиск по кодовой базе (`search_codebase`) — 4 шт.
*   `SKILL_crash_analysis_search_codebase` — `search_codebase` падает с `[migration] Tool result missing` в длинной сессии.
*   `SKILL_crash_searchcodebase-any-pattern-migration-marker` — `search_codebase` при любом числе паттернов возвращает маркер миграции (индекс нестабилен).
*   `SKILL_crash_searchcodebase-multipattern-migration-marker` — `search_codebase` с 3+ regex-паттернами (или в большой пачке вызовов) обрезает ответ маркером миграции.
*   `SKILL_crash_searchcodebase-timeout` — `search_codebase` зависает по таймауту или возвращает пустоту.

---

## 5. Git и параллельная работа — 4 шт.
*   `SKILL_crash_git_commit-sweeps-foreign-staged` — `git commit` без pathspec подметает чужой staged параллельной ноги.
*   `SKILL_crash_git_parallel-leg-rebase-reverts-worktree` — параллельная нога сделала rebase, рабочее дерево откатилось, своя работа ушла в stash.
*   `crash_git-push-says-up-to-date-but-ahead` — `git push` пишет `Everything up-to-date`, но ветка всё ещё `ahead` от `origin/master`.
*   `SKILL_crash_git_push_gh001_large_file.md` — push отвергнут GH001: в незапушенном коммите autosave blob >100 МБ (jdk17-temurin); лечится `.gitignore` + пересборкой незапушенных коммитов по слову владельца. ПОВТОРЫ: 1.

---

## 6. Creo, CREOSON и чтение моделей — 5 шт.
*   `SKILL_crash_creoson-open-keeps-other-model` — `file:open` по полному пути не переключает окно, запись уходит в открытую модель с тем же именем.
*   `SKILL_crash_creoson-search-pro-visibility` — `Unknown Model Extension` при верном пути: папки нет в списке `Z:\PTC\Work\search.pro`.
*   `SKILL_crash_creoson-open-prt1-extension` — `file:open` падает, если передано имя с версией `.prt.1` вместо `.prt`.
*   `SKILL_crash_creo-text-not-binary` — поиск фич и компонентов бинарными сигнатурами вместо чтения текстового заголовка `#UGC:2` и имён полей.
*   `SKILL_crash_pdf-roots-two-lists` — поиск PDF пуст при живых парах в базе знаний (расхождение `scan_roots` и `kb_roots`).

---

## 7. Автономный Python-агент (порт 8765) и Ollama — 7 шт.
*   `SKILL_agent-frozen` — HTTP-сервис на порту 8765 слушает (`LISTENING`), но не отвечает на запросы (`Timeout` / `Connection closed`).
*   `SKILL_crash_agent-duplicate-restart-race` — после рестарта запущены два процесса `python agent.py` в гонке со сторожем `ctl --watch`.
*   `SKILL_crash_agent_corruption` — после рестарта агент отвечает старым кодом или падает с `SyntaxError`.
*   `SKILL_crash_agent_silence` — исполнитель закончил ход рассуждением без вызова инструмента и встал в простой.
*   `SKILL_crash_agent_silent-death_noport-8765` — процесс агента молча завершился без записи ошибки в журнал, порт 8765 закрыт.
*   `SKILL_crash_login-stale-memory` — вход в агента не проходит при верном пароле из-за рассинхрона источников.
*   `SKILL_crash_ollama-ansi-stderr-falseexit` — `ollama stop/rm/create/ps` печатает ANSI-спиннер в stderr, вызывая ложный `NativeCommandError` в PowerShell.

---

## 8. Контекст Cline, сессии и протокол — 9 шт.
*   `SKILL_crash_cline_longsession_context_death` — окно Cline молча обрывается после длинной сессии при генерации большого ответа.
*   `SKILL_crash_context-limit-interruption` — задача прерывается из-за переполнения контекста или лимитов инструментов.
*   `SKILL_crash_session-interruption` — внезапный обрыв связи или генерации на полуслове.
*   `SKILL_crash_omission_of_revive_protocol` — пропуск обязательных шагов диагностики при получении сигнала `REVIVE` или крахе.
*   `SKILL_crash_protocol_omission` — пропуск обязательной записи или обновления счётчика в базе крахов.
*   `SKILL_crash_chatloop_reports-inventwork-not-pettles` — исполнитель выдумывает лишнюю работу вместо честного отчёта «задача завершена».
*   `crash_path-guessed-by-analogy` — путь к папке придуман по аналогии с соседней и падает с `PathNotFound`.
*   `crash_deleted-house-file-without-word` — домовой файл удалён вне `tmp` и `backup` без прямого слова пользователя.
*   `SKILL_crash_malformed-tool-call` — модель печатает аргументы инструмента без обрамляющей пары тегов вызова (одиночный тег параметра без открывающего тега вызова): инструмент не исполняется, «нога встаёт» (3× 20.11.2026).

---

## 9. Пробы, тесты, GUI и обновления — 13 шт.
*   `SKILL_crash_destructive-probe-rerun` — разрушительная проба (`kill_creo`, `delete`, перезапись) запущена повторно из старого скрипта в `tmp`.
*   `SKILL_crash_missing-temp-artifacts` — временные файлы в `tmp` потеряны к моменту следующего шага.
*   `SKILL_crash_probe-buffer-swallows-output` — фоновый прогон Python при таймауте оставляет пустой файл перенаправления из-за буферизации вывода.
*   `SKILL_crash_probe-dialog-hang-and-pollutes-settings` — автопрогон окна зависает на модальном `messagebox` или портит боевые настройки программы.
*   `SKILL_crash_gui-helper-returns-wrong-type` — окно `tkinter` зависает после подключения к общему каркасу `ui_common`.
*   `SKILL_crash_strict_test_stamp-missing` — проверка `strict_test.py` падает при записи отчёта с `NameError: name 'STAMP' is not defined`.
*   `SKILL_crash_regex_extraction_triple_quote_loop` — бесконечный цикл при извлечении блоков кода в тройных кавычках регулярным выражением.
*   `SKILL_crash_handling` — петля из-за превышения лимитов инструментов или длинных цепочек команд; алиас-подпись `crash_renameitem_denied-under-held-handle` (rename директории отказан под held-handle сторожа/писателя; запрет повторов §4.7, copy + ASK на тихое окно, 1 попытка junction); ПОВТОРЫ: 12.
*   `SKILL_crash_scheduler-fire-skip` — задача планировщика с триггером повторения не стартует в расчётное время.
*   `SKILL_crash_update-version-mismatch` — версия обновления не гаснет из-за расхождения `engine.VERSION` и `APP_VERSION` или кэша GitHub.
*   `crash_appjs-syntaxerror-no-uicheck` — синтаксическая ошибка в `app.js`/`index.html` ушла без проверки в headless-браузере.
*   `crash_bat_no_dry_run_flag` — лаунчер `.bat` запущен без ключа пробы и сразу выполнил необратимое действие.
*   `crash_update-test-self-overwrite` — проверка обновления перезаписывает эталонный файл сама собой.
*   `SKILL_crash_plm_network_db_schema_v7` — скан сетевой базы узла `Z:` падает `no such column: regen_state` (база v7, код v12): миграция `7→12` до скана, гейт `PLM_ALLOW_NETWORK_DB`, тест `test_scheduler_v259.py`; ПОВТОРЫ: 1.

*   `SKILL_crash_task_router_passthrough_empty_result` — субагент в `task` завершается `completed`, но `task_result` пуст при малой порции из-за бага tool-passthrough у llm_router; связан с `task-localmodel-empty-output`; ПОВТОРЫ: 1.

=== END ===

## Дозарегистрировано 09.12.2026 (финальная сверка)

- `SKILL_crash_python_mass-script-drops-def-headers.md` — Use when: массовый скрипт правки по def-блокам пишет только тело функции, теряя строку def — файл падает с IndentationError.
