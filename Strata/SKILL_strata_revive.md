---
name: strata_revive
system: STRATA
description: Алгоритм реанимации стека (llm_router + Strata) после перезагрузки системы или сбоя сервисов.
when: после перезагрузки, не цепляются модели, stand_gateway, ключ Strata, 401, llm_router, рестарт, не работает API
priority: critical
date: 03.12.2026
executor: Kilo
---

## Суть метода (инвариант при смене движков)
- клиенты (IDE, Агент, скрипты) всегда настраиваются один раз на статичный фасад (`127.0.0.1:11510`, ключ `sk-local-router`), а не на порт движка с плавающим токеном;
- роутер перед каждым запросом сам находит самый свежий по `mtime` файл состояния движка (`native-instances\*.json`) и подставляет актуальный `api_key` в `Authorization`;
- при любом обновлении Strata или замене роутера принцип сохраняется — меняется только функция поиска актуального файла состояния (`strata_key()`).

# SKILL: Strata Revive (Реанимация стека)


При обнаружении проблем с доступом к моделям (ошибки 401/403/500) или отсутствии ответа от `127.0.0.1:18500` или `127.0.0.1:11510` после перезагрузки, немедленно примени этот протокол.

## 1. Диагностика и восстановление

### Шаг 0: Однострочник экстренного восстановления (ключ + приоритет)

Факт 03.12.2026: в `native-instances` файлы именованы UUID (живые: `20f06159-…json`, `23c9047a-…json`); имя `app-1.json` — это первая instance, если она есть. Однострочник читает `api_key` свежего instance-JSON (или `app-1.json`, если он есть), бэкапит `kilo.jsonc`, ставит статичный `sk-local-router` и переводит процессы `strata*` в `BelowNormal`:

```powershell
$f=(Get-ChildItem "$env:USERPROFILE\.strata\data\native-instances" | Sort-Object LastWriteTime -Descending | Select-Object -First 1); $k=(Get-Content $f.FullName -Raw -Encoding UTF8 | ConvertFrom-Json).api_key; $p="$env:USERPROFILE\.config\kilo\kilo.jsonc"; Copy-Item $p "$p.bak" -Force; [IO.File]::WriteAllText($p,((Get-Content $p -Raw) -replace '"apiKey"\s*:\s*"[^"]*"','"apiKey": "sk-local-router"'),(New-Object Text.UTF8Encoding $false)); Get-CimInstance Win32_Process -Filter "Name LIKE '%strata%'" | ForEach-Object { (Get-Process -Id $_.ProcessId).PriorityClass='BelowNormal' }
```

Заметки: `WriteAllText` — UTF-8 без BOM (BOM ломает JSONC-парсер); статичный ключ остаётся, `$k` печатается только для журнала; приоритет чужих процессов меняется только с админ-прав.

### Шаг 1: Проверка порта 11510 (llm_router)
**Цель:** Убедиться, что вместо старого `stand_gateway` работает новый `llm_router`.
1. **Запрос:** `GET http://127.0.0.1:11510/v1/models` (или `Invoke-WebRequest`).
2. **Если не отвечает или ошибка:**
   - Проверь процесс: `Get-NetTCPConnection -LocalPort 11510`. Если PID указывает на старый `stand_gateway.py`, убей его.
   - Проверь автозагрузку: `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\stand_gateway.vbs`.
   - Если файл старый или отсутствует, перепиши его (см. `SKILL_edit_gotchas.md`) для запуска:
     `pythonw.exe -X utf8 D:\AI\tools\llm_router\llm_router.py`
   - Запусти `D:\AI\tools\agent\loop_watch\loop_watch_hide.bat` для активации сторожа.
3. **Результат:** Ответ `200 OK` с JSON-списком моделей.

### Шаг 2: Проверка Strata (18500) и сторожа
**Цель:** Проверить работу основного инференс-движка и системы защиты от петель.
1. **Проверка Strata:** `GET http://127.0.0.1:18500/v1/models`.
2. **Если Strata не активна:**
   - Проверь наличие процессов `strata` или `strata-desktop`.
   - Если не запущен, запусти `strata_serve.vbs` из папки `Startup`.
3. **Проверка сторожа:** Убедись, что процесс `pythonw.exe` с аргументом `loop_watch` активен. Если нет — запусти `D:\AI\tools\agent\loop_watch\loop_watch_hide.bat`.

### Шаг 3: Синхронизация API-ключа и приоритетов
**Цель:** Устранить ошибку `401 Unauthorized` из-за несовпадения ключей.
1. **Чтение ключа:** Найди актуальный `api_key` в `C:\Users\User\.strata\data\native-instances\*.json`.
2. **Обновление Kilo:** 
   - Сделай бэкап `C:\Users\User\.config\kilo\kilo.jsonc.bak`.
   - Впиши `api_key` в секцию `provider["3"].options.apiKey`.
3. **Применение приоритета:** Запусти `D:\AI\tools\agent\strata_low_prio.ps1`, чтобы Strata не съела все ресурсы системы.
4. **Финальная проверка:** Повтори `GET http://127.0.0.1:18500/v1/models`. Если `200 OK` — **ОБЯЗАТЕЛЬНО** скажи пользователю: "Стек восстановлен. Пожалуйста, выполните `Developer: Reload Window` в Kilo Code".

## 2. Связи
- **Связанные крахи:** `crash\SKILL_crash_task-localmodel-empty-output` (если ключ верный, но ответа нет).
- **Связанные скиллы:** `Strata\SKILL_strata_index`, `CORE\CULTURE_files`.
