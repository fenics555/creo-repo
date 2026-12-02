---
name: runcommands_gitpush_post_no_response
system: CRASH
description: Use when: git push висит до таймаута («сеть легла») — СНАЧАЛА проверь размер объектов в origin/master..master: крупный файл (>100 МБ) в локальных коммитах залипает POST git-receive-pack
when: git push, hang, timeout, git-receive-pack, large file, >100MB, rar, object size, postBuffer, ssh
date: 01.12.2026
updated: 02.12.2026
executor: Kilo
task: релиз V224, push D:\AI\tools (8e97ca6 -> ee6bbdc)
ОШИБКА (дословно, для grep):
shell tool terminated command after exceeding timeout 25000 ms
СИМПТОМ: реальный `git push` висит после `pre-push` (тесты OK) и заголовка `POST .../git-receive-pack` — ответа нет; `--dry-run` и `ls-remote` проходят, auth (`Authorization: Basic`) отдаётся.
ПРИЧИНА (подтверждено 02.12.2026): в локальных коммитах (`origin/master..master`) оказался ФАЙЛ ~1 ГБ — `agent/plm_reader.rar` (1022917660 байт, коммит 3f27bba). git честно пытается залить его в POST → «зависание». GitHub файлы >100 МБ всё равно отвергает.
  ЧТО НЕ ПРИ ЧЁМ (опровергнуто): песочница агента, `pre-push` хук (`--no-verify` тоже висел), прокси, `http.postBuffer`/chunked. Обходной транспорт не нужен: обычный `curl POST github.com` → 404 за 0.38 с; `receive-pack` endpoint → 401 за 0.35 с; `git fsck` чист.
ПРОФИЛАКТИКА (порядок важен):
1. ПЕРВЫМ делом — размер объектов в пуше: `git log --oneline --stat origin/master..master` (искать `Bin ... <N> bytes`), либо `git rev-list --objects origin/master..master`.
2. Крупный файл вырезать из ЛОКАЛЬНОЙ истории: `git rebase --onto origin/master <коммит-с-файлом> master` (коммиты не запушены → безопасно); файл на диске оставить untracked или удалить.
3. В `.gitignore` — крупные артефакты (`*.rar`, `*.db`, `data/`).
4. Только ПОТОМ — сетевая диагностика (SSH/прокси/postBuffer), и то лишь если пак мал.
5. Приёмка landing — `git ls-remote origin HEAD` == `git rev-parse HEAD`.
ПОВТОРЫ: 2

Связан с `SKILL_crash_command-30s-timeout` (там таймаут как симптом, здесь — крупный объект как причина).
