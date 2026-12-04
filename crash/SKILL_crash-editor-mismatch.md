---
name: crash-editor-mismatch
system: CRASH
description: Use when: editor падает с «text not found» из-за расхождения old_text после частичной правки или смены контекста
when: editor-mismatch, text not found, mismatch, old_text mismatch
date: 16.09.2026
executor: Cline (облако/локально)
task: правка PASSPORT.md (СПЕКА 44в)
---

ОШИБКА (дословно, для grep):
Editor operation failed: No replacement performed: text not found in [FILE]
СИМПТОМ: вызов editor возвращает ошибку вместо правки, хотя old_text, по мнению исполнителя, совпадает с состоянием файла.
ПРИЧИНА: old_text взят из прежнего состояния, а файл между вызовами изменился (предыдущая правка или insert_line), либо тонкие расхождения кодировки/экранирования.
ПРОФИЛАКТИКА:
1. Перед каждым вызовом editor — свежее чтение файла (read_files), чтобы old_text был актуальным.
2. Для больших файлов — проверить наличие якоря (findstr/Select-String) до замены.
3. Если расхождение держится — временный Python-скрипт с заменой по маркеру (Anchor Patch).
ПОВТОРЫ: 3
ЖИВОЙ СЛУЧАЙ (04.12.2026, Kilo, тема FENnotKVN, этап 5): незафиксированная прежней ногой строка `edit-miss (повторов 2)` в `INBOX.md` закрыта при старте задачи по слову владельца (запись сторожа 04.12 10:09:38, чужая нога — не эта). Фиксация + очистка INBOX; правило — `SKILL_crash_constitution.md` «Очистка INBOX».
ЖИВОЙ СЛУЧАЙ (03.12.2026, Kilo, тема llm_router): незафиксированная прежней ногой строка `edit-miss (повторов 2)` в `INBOX.md` закрыта при старте задачи (INBOX прочитан свежей цитатой, сверка с `messages.json` прежней ноги не проводилась — запись взята из самого INBOX). Фиксация + очистка INBOX; правило — `SKILL_crash_constitution.md` «Очистка INBOX».