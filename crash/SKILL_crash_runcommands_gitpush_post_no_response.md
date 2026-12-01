---
name: runcommands_gitpush_post_no_response
system: CRASH
description: Use when: git push --dry-run проходит, а реальный push в run_commands висит до таймаута — POST git-receive-pack отправлен, ответа нет
when: git push, hang, timeout, send-pack, git-receive-pack, POST, no response, sandbox, detached
date: 01.12.2026
executor: Kilo
task: релиз V224, push D:\AI\tools (8e97ca6)
ОШИБКА (дословно, для grep):
shell tool terminated command after exceeding timeout 25000 ms
СИМПТОМ: реальный `git push` зависает после `pre-push` (тесты OK) и заголовка `POST .../git-receive-pack` — ответа нет 25–29 с, шаг убит таймаутом консоли; `--dry-run` той же ветки проходит за ~1.2 с.
ПРИЧИНА: ФАКТ (git_push_diag2.log, стр. 213–221): POST-заголовок отправлен (chunked), `Recv` нет; GCM отдал кред не-интерактивно за ~150 мс (`GCM_INTERACTIVE=never`). ПРЕДПОЛОЖЕНИЕ: песочница/подтверждение мутирующего git-вызова не даёт ответ на POST; блокирующий пайп усугубляет (30-с таймаут убивает процесс, оставляя осиротевший `send-pack`).
ПРОФИЛАКТИКА:
1. Реальный push — не блокирующим пайпом, а детачем: `Start-Process` с `GIT_TRACE=1`, `GIT_CURL_VERBOSE=1`, `-c http.version=HTTP/1.1`, вывод в лог урны, завершение проверкой статуса процесса (`HasExited`/exit code).
2. Если `--dry-run` прошёл, а реальный висит — сначала проверить песочницу/подтверждение мутирующего вызова и осиротевшие `git.exe`/`git-remote-https.exe`, потом транспорт.
3. Ограничители зафиксированы в User-среде: `GIT_TERMINAL_PROMPT=0`, `GCM_INTERACTIVE=never` (проверено 01.12.2026).
4. Приёмка landing — `git branch -r --contains <hash>`, не только `status -sb`.
ПОВТОРЫ: 1

Связан с `SKILL_crash_command-30s-timeout` (не дословно: там таймаут как симптом, здесь — затык POST как причина).
