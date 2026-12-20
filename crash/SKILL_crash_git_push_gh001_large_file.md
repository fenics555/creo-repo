---
name: crash_git_push_gh001_large_file
system: CRASH
description: Use when: git push отвергнут GH001 — в незапушенном коммите blob >100 МБ
when: git, push, pre-receive, GH001, large file, jdk, autosave, 100 MB
date: 20.12.2026
executor: Kilo
task: снятие блокера GH001 в D:\AI\tools (слово владельца 20.12.2026)
ОШИБКА (дословно, для grep):
remote: error: File jdk17-temurin/jdk-17.0.21.1+2/lib/modules is 123.04 MB; this exceeds GitHub's file size limit of 100.00 MB
remote: error: GH001: Large files detected.
remote: pre-receive hook declined
СИМПТОМ: `git push origin master` отклонён целиком: блокируются все незапушенные коммиты ветки, включая безобидные autosave; локально история живая, на GitHub — ничего.
ПРИЧИНА: FACT — autosave `c261a53` закоммитил дерево JDK (папка лежала в репозитории, `jdk17-temurin/` отсутствовал в `.gitignore`); GitHub лимит blob 100 МБ.
ПРОФИЛАКТИКА:
1. `jdk17-temurin/` (как и `jdk17/`) обязан быть в `.gitignore` `D:\AI\tools` — проверено: `b57cd86`.
2. Перед push — `git log origin/master..master --name-only` на крупные бинарники; `.gitignore` не спасает уже записанные blob'ы.
3. Пересборка незапушенных коммитов только с прямого слова владельца: `git rebase origin/master --exec 'git rm -r --cached --ignore-unmatch jdk17-temurin && git commit --amend --no-edit'`; файлы на диске не удалять; чужое staged не трогать (§3 parallel_legs).
4. После пересборки — штатный `git push origin master` с проверкой `[pre-push] OK`; приёмка: `git log origin/master..master --name-only | Select-String jdk` пусто.
ПОВТОРЫ: 1 (20.12.2026)
