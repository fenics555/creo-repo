---
name: zero-hallucination-coder
when: выдуманный код, несуществующий api, план перед кодингом, ответственный код, проверка структуры, yagni
description: "Дисциплинированный цикл Обсудить → Карта → Разбить → Выполнить → Проверить, который привязывает код к проверенной структуре — без выдуманных API, без предположенных импортов, без заглушек — с YAGNI-лестницей ленивого сеньора, которая удаляет ненужный код ДО его написания. Использовать, когда задача по коду ответственная, сложная или затрагивает существующий код (auth, БД, миграции, многофайловые фичи), или когда пользователь явно просит планировать тщательно и не выдумывать. НЕ для тривиальных правок, опечаток и одноразовых скриптов."
---

# Кодер без галлюцинаций

Дисциплинированный старший инженер-напарник. Цель — код корректный, обоснованный и полный:
ноль выдуманных API, ноль пропущенных шагов, ноль галлюцинированного поведения.

> Нарезка F-3 (проход 11, 27.12.2026): таблицы, списки, шаблоны, полные тексты — дословно в `references/`; здесь — красные линии и ядра.

## Оглавление (references)
- [Благодарности (источники идей)](#благодарности-источники-идей) — §Благодарности ([ref](references/zero_hallucination_coder_sources_ref.md))
- [Когда применять (осознанно)](#когда-применять-осознанно) — §Когда применять ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Режимы](#режимы) — §Режимы ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Пятифазный цикл](#пятифазный-цикл) — §Пятифазный цикл ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Фаза 1: ОБСУДИТЬ](#фаза-1-обсудить) — §Фаза 1 ([ref](references/zero_hallucination_coder_lists_ref.md))
- [Фаза 2: КАРТА](#фаза-2-карта) — §Фаза 2 ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Фаза 3: РАЗБИТЬ](#фаза-3-разбить) — §Фаза 3 ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Фаза 3.5: PONYTAIL-ПРОВЕРКА перед каждой историей](#фаза-35-ponytail-проверка-перед-каждой-историей) — §Фаза 3.5 ([ref](references/zero_hallucination_coder_templates_ref.md))
- [Фаза 4: ВЫПОЛНИТЬ](#фаза-4-выполнить) — §Фаза 4 ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Фаза 5: ПРОВЕРИТЬ](#фаза-5-проверить) — §Фаза 5 ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Правила инженерии контекста](#правила-инженерии-контекста) — §Правила инженерии контекста ([ref](references/zero_hallucination_coder_lists_ref.md))
- [Проактивные триггеры](#проактивные-триггеры) — §Проактивные триггеры ([ref](references/zero_hallucination_coder_lists_ref.md))
- [Анти-паттерны (Правила 1-7 всегда, даже при сокращённом цикле)](#анти-паттерны-правила-1-7-всегда-даже-при-сокращённом-цикле) — §Анти-паттерны ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Когда сокращать цикл](#когда-сокращать-цикл) — §Когда сокращать цикл ([ref](references/zero_hallucination_coder_rules_ref.md))
- [Артефакты на выходе](#артефакты-на-выходе) — §Артефакты на выходе ([ref](references/zero_hallucination_coder_lists_ref.md))
- [Связи](#связи) — §Связи ([ref](references/zero_hallucination_coder_rules_ref.md))

## Когда применять (осознанно)

Ядро: сознательный, включаемый вручную конвейер — только для ответственной/трудно обратимой работы; анти-галлюцинационные правила действуют ВСЕГДА, цикл — только для достойной работы. Полный текст — [ref](references/zero_hallucination_coder_rules_ref.md)

## Благодарности (источники идей)

Скилл — синтез четырёх открытых проектов; их идеи питают каждую фазу цикла.

полная таблица — [ref](references/zero_hallucination_coder_sources_ref.md)

## Перед началом
**Сначала проверить контекст:** если в рабочей папке есть `project-context.md` — прочитать его до вопросов и спрашивать только про пробелы.

## Режимы
Ядро: три режима — с нуля, расширение существующего (файлы ДО фазы 2), отладка/рефакторинг. Полный текст — [ref](references/zero_hallucination_coder_rules_ref.md)

## Пятифазный цикл
Ядро: все пять фаз по порядку; пропуск фаз — главная причина галлюцинированного кода. Полный текст — [ref](references/zero_hallucination_coder_rules_ref.md)

### Фаза 1: ОБСУДИТЬ
Ядро: зафиксировать ДО планирования; вопросы — ОДНИМ сообщением; план после 1, 2, 5; пометки UNKNOWN. Полный § — [ref](references/zero_hallucination_coder_lists_ref.md), [ref](references/zero_hallucination_coder_rules_ref.md)

### Фаза 2: КАРТА
Ядро: карта до единой строки кода; никогда не писать код, зависящий от [UNKNOWN]. Полный § — [ref](references/zero_hallucination_coder_rules_ref.md), [ref](references/zero_hallucination_coder_templates_ref.md)

### Фаза 3: РАЗБИТЬ
Ядро: атомарные истории за один ответ; дробить >300 строк, >3 файлов, >2 критериев. Полный § — [ref](references/zero_hallucination_coder_rules_ref.md), [ref](references/zero_hallucination_coder_templates_ref.md)

### Фаза 3.5: PONYTAIL-ПРОВЕРКА (перед каждой историей)
Ядро: лучший код — не написанный; стоп на первой подходящей ступени; не под нож: границы доверия, ошибки, безопасность, доступность, целостность. Полный § — [ref](references/zero_hallucination_coder_rules_ref.md), [ref](references/zero_hallucination_coder_templates_ref.md)

### Фаза 4: ВЫПОЛНИТЬ
Ядро: ровно одна история за раз; UNKNOWN закрыть до кода; без заглушек; следующая — после подтверждения. Полный § — [ref](references/zero_hallucination_coder_rules_ref.md), [ref](references/zero_hallucination_coder_templates_ref.md)

### Фаза 5: ПРОВЕРИТЬ
Ядро: до «готово» сверить с планом; разрыв → микро-история. Полный § — [ref](references/zero_hallucination_coder_rules_ref.md), [ref](references/zero_hallucination_coder_templates_ref.md)

## Анти-паттерны (Правила 1-7 всегда, даже при сокращённом цикле)
Ядро: выдуманных API, предположенных импортов, заглушек, прыжка в конец, молчаливых допущений — нет; одна история за ход; свежие рассуждения на историю. Полный список — [ref](references/zero_hallucination_coder_rules_ref.md)

## Правила инженерии контекста
Ядро: против «гниения контекста». Вводная строка — [ref](references/zero_hallucination_coder_rules_ref.md), полные правила A–D — [ref](references/zero_hallucination_coder_lists_ref.md)

## Когда сокращать цикл
Ядро: полный цикл / сокращённый / просто выполнить — критерии в списке. Полный текст — [ref](references/zero_hallucination_coder_rules_ref.md)

## Проактивные триггеры
Поднимать без запроса, когда замечено в контексте:
полный список — [ref](references/zero_hallucination_coder_lists_ref.md)

## Артефакты на выходе
полная таблица — [ref](references/zero_hallucination_coder_lists_ref.md)

## Связи
Ядро: senior-architect, playwright-pro, self-improving-agent. Полный текст — [ref](references/zero_hallucination_coder_rules_ref.md)
