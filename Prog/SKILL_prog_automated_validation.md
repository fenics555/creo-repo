---
date: 24.12.2026

name: prog_automated_validation
system: Программирование
description: ## КОНЦЕПЦИЯ
when: lint, format, check, validate, verify, clean, type-check, static-analysis, pre-commit, anti-overengineering, приёмка, сдача владельцу, итоговый отчёт, живая проверка, тестирование программы
priority: critical
executor: Cline
---

## КОНЦЕПЦИЯ
Конвейер «Quality Gate»: субъективное «кажется, работает» → объективное «код прошёл все проверки». Цель — не пускать в репозиторий грязный код, ошибки типов, нарушения стиля и over-engineering.

## КОНВЕЙЕР ПРОВЕРОК (QUALITY PIPELINE)

### 1. Чистота (Cleanliness)
- **Trailing whitespace**, **пустая строка в конце файла**, кавычки/отступы по стандарту проекта.

### 2. Анти-Overengineering (Scope Control)
- **Scope:** не затронуты файлы/области вне запроса.
- **Complexity:** нет лишних абстракций/зависимостей.
- **Simplicity:** есть ли проще (Simplest first)?

### 3. Структура (Structure)
- Порядок импортов, современный синтаксис, валидность конфигов.

### 4. Статический анализ (Static Analysis)
- **Linting** (`flake8`), **Type checking** (`mypy`) — ошибки до выполнения.

### 5. Целостность (Integrity)
- **Unit/Regression tests**; **Correctness:** код делает то, что обещает имя (не только компилируется).

### 6. Мосты (Закон №7)
- **API:** каждая `tool.json → commands` имеет хендлер в `build_api().schema()`.
- **CLI/HTTP/UI:** вход существует и зовёт тот же движок.
- **README+smoke:** все мосты описаны/покрыты.
- **Машинный гейт:** `python D:\AI\tools\AUDIT_PROGRAMM\check\bridge_check.py` → exit 0 (он же в `make_version_json.py` и `pre-push`). Ненулевой код = блокер.

### 7. Живая приёмка (Live Acceptance)
*До слова «Готово», строго по порядку. Мок-smoke и сухой `import` ≠ приёмка.*
1. **Живой запуск** реального сервера/окна (HTTP/API-мост, GUI), не только импорт/моки (`Prog\SKILL_prog_unit_testing.md`).
2. **Прокликать UI вживую (Playwright):** каждая кнопка/поле (`N/N`), каждый HTTP-ответ (нет `500/404/обрыва`), `console.error == 0`. Нет UI/HTTP — `N/A` с причиной. Playwright нет — headless Chrome: изолированный `--user-data-dir` в урне, `node --check` на `<script>`, `console.error == 0`.
3. **Сквозной прогон всех мостов** (CLI+`api\in|out`+HTTP+UI, негативы: пустой ввод, недоступный сервис, кривой JSON) — честная ошибка движка, не падение/молчание/500.
4. **Вычитка логов** за окно теста: свой лог + журнал `D:\AI\tmp\log\home\YYYY-MM-DD.jsonl`; гейт `python D:\AI\tools\agent\home_log.py --gate --since <ts_start> --program <name>` → exit 0. `errors>=1`/`Traceback` = приёмка не пройдена. Инструмент пишет в единый журнал по своему слою (`BRIDGE/PLM/LLM`).
5. **Запрет сдачи** при непройденном гейте.
6. **Супер-тест UI (`--test-all-ui`):** встроенный headless-Chrome CDP-тест сам прокликивает каждую кнопку/поле (настройки, `+`/`−`, дерево, чип-фильтры, поиск, диагностика), `console.error==0`; без `PASS` «готово» запрещено (22.12.2026). Реальные POST на сайт в тесте не жмутся (проверка наличия); handler-зависимые (диагностика) — mock-fetch.

## ПОДТВЕРЖДЕНИЕ КАЧЕСТВА (CONFIRMATION)
В отчёте по каждой задаче:
1. **Linting/Formatting:** `[OK]` (инструменты). 2. **Scope/Complexity:** `[OK]` (нет over-engineering). 3. **Static Analysis:** `[OK]`. 4. **Tests:** `[OK]` (N пройдено).
5. **Live Acceptance (Этап 7):** `[OK]` с числами — UI `N/N`, ручки мостов `M/M`, HTTP без `500/404/обрыва`, `console.error==0`, гейт `home_log --gate` `errors=0` (`exit 0`), честный дисклеймер о побочных действиях (реальные отправки/записи/вызовы); нет UI/HTTP — `N/A`.

## ПРАВИЛА ПРИМЕНЕНИЯ
- Не игнорировать предупреждения линтера.
- **Сначала тесты, потом коммит**; тесты упали → не завершать.
- **Запрет ложной валидации:** без факта (тест/визуальная спека) не писать «выглядит хорошо».
- **Компиляция ≠ Корректность:** работает, но не по имени/логике = провал.
- Не запускаются тесты — сообщить в отчёте, причину, альтернативу.
- **Автоматизируй:** частые проверки → временный скрипт всей цепочки одной командой.

## СТАНДАРТ RC 0/1/2 И `_paths.py` (24.12.2026)
Все новые автопроверки/гейты:
1. **Корни — только из `D:\AI\tools\AUDIT_PROGRAMM\check\_paths.py`** (`AGENT_DIR`, `PROBA_DIR`, `URN_DIR`, `TMP_LOG_DIR`, `AI_ROOT`, `PLM_DIR`, `ensure_agent_on_path()`); никаких литералов `D:\AI\...` в коде (перенос папки ломает гейт — грабля `CORE\SKILL_core_grabli_general.md`).
2. **Честный RC:** `0` — PASS/чисто; `1` — дефекты/FAIL; `2` — нечего/ошибка вызова. «Всегда 0» запрещён. Авто-гейт (nightly/pre-push) — только с честным RC; анализатор без RC — отчёт, вердикт ставит ревьювер.
Реестр/контракт — `D:\AI\tools\AUDIT_PROGRAMM\README.md`.
