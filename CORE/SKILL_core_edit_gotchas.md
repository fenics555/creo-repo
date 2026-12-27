---
name: core_edit_gotchas
system: Программирование
description: Use when: правишь файлы (editor/write_file), пишешь команды PowerShell с кавычками, запускаешь .ps1 с кириллицей, видишь «text not found», «не распознано как имя командлета», «Непредвиденная лексема». Живые грабли дома + обходы.
when: editor, write_file, old_text, якорь, кавычки, BOM, кириллица, ps1, PowerShell, -Command, text not found, лексема, ANSI, ollama stop, regex, lookbehind, многострочный, CRLF, EOL, LF, мохибейк, обрубок строки, amend, version.json, pre-push, манифест, RASHOZHDENIYA
priority: critical
date: 13.11.2026
executor: Cline
---

# ГРАБЛИ ПРАВКИ ФАЙЛОВ И КОМАНД (живые, с обходами)

> Каждая грабля стоила ходов. Читать нужный раздел ПЕРЕД правкой. Разведка — `CORE\SKILL_core_recon.md` §0–§2.

**Навигация:** редактор §1–§16 · консоль §4–§13 · кодировки/EOL §2/§15/§21 · Creo/БД/JS §18/§23/§27.

**Предусловие (прочитать ДО правки):**
- **`CORE\SKILL_core_recon.md` §0–§2** — сначала метрики файла (размер/строки/BOM/EOL, уникален ли якорь), потом выбор инструмента (§0 этого файла). **Метрики первичны** — иначе выбор `editor`/`-replace`/пересоздания неверен. **НЕ про сами грабли** — про вход в правку.

---

> Нарезка батчем F-3 (проход 1, 27.12.2026): листинги, кодовые блоки и примеры вынесены дословно в `references/`; здесь — маршрут, красные линии и ядра граблей.
## Оглавление (references)
- [Грабли редактора и якорей](references/edit_grabli_editor_and_anchors_ref.md)
- [Грабли консоли и PowerShell](references/edit_grabli_console_and_powershell_ref.md)
- [Грабли кодировок, EOL и прогона](references/edit_grabli_encoding_and_runtime_ref.md)
## 0. МАРШРУТ ПЕРЕД ПРАВКОЙ (разведка → выбор метода)
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 1. САМАЯ ЧАСТАЯ: `text not found` ПРИ ТОЧНО СУЩЕСТВУЮЩЕМ ТЕКСТЕ
**Обход (жёсткий порядок):**
3. Уникальность якоря до правки:
4. После правки — `Select-String -Pattern '<маркер>'` — применилась.
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 2. `editor` СОЗДАЁТ ФАЙЛ БЕЗ BOM → КИРИЛЛИЦА В `.ps1` ЛОМАЕТ ПАРСЕР
**Правило:** русские `.ps1` после `editor` — всегда `ParseFile` + BOM; массовые замены — `UTF8Encoding($true)`.
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 3. `editor` МОЖЕТ СХЛОПНУТЬ ФАЙЛ В ОДНУ СТРОКУ
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 4. КАВЫЧКИ В `-Command` / `cmd /c` → ОБРЫВ ВЫЗОВА
2. Кириллицу и сложные строки — только через файл.
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 5. (полный §5 — ref)
## 6. `old_text` НЕ СОВПАЛ — СМ. §1
## 7. РЕГУЛЯРКИ: LOOKBEHIND ПЕРЕМЕННОЙ ДЛИНЫ НЕ ПОДДЕРЖАН
[якорь](references/edit_grabli_console_and_powershell_ref.md#-7-регулярки-lookbehind-переменной-длины-не-поддержан)

## 8. ЯКОРЬ «ЗАГОЛОВОК» СЪЕДАЕТ РАЗДЕЛ
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 9. БОЛЬШОЙ `new_text` (> 5–6 КБ) → ТАЙМАУТ `editor` И ПЕТЛЯ В `Thinking`
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 10. НЕОПРЕДЕЛЁННАЯ ПЕРЕМЕННАЯ = БЕЗЗВУЧНЫЙ ДЕФЕКТ
**Правило:** после правки скрипта — проверка определённости:
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 11. БОЛЬШИЕ ФАЙЛЫ И КИРИЛЛИЦА В `print()`
1. Файл > 40 КБ целиком не читать — диапазонами по якорю (`Select-String` → `read_files` start/end).
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 12. РЕГИСТР: POWERSHELL НЕ РАЗЛИЧАЕТ, PYTHON РАЗЛИЧАЕТ
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 13. `python -c` ИЗ POWERSHELL ЛОМАЕТСЯ НА КАВЫЧКАХ
cmd /c "python -X utf8 <путь>.py > <путь>_out.txt 2>&1"
Временный `.py` — в урну `D:\AI\tmp\log\urn\<исполнитель>\`, удалить сразу.
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 14. КИРИЛЛИЦА В `old_text` — СМ. §1
## 15. СКРИПТ-ПИСАТЕЛЬ РОНЯЕТ CRLF → ВЕСЬ ФАЙЛ «ИЗМЕНЁН»
**Замер EOL (читать байты из файла):**
$p='<файл>'; $b=[IO.File]::ReadAllBytes($p); $s=[IO.File]::ReadAllText($p)
"BOM=$(($b[0] -eq 239)) CRLF=$([regex]::Matches($s,\"`r`n\").Count) LF0=$([regex]::Matches($s,\"(?<!`r)`n\").Count)"
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 16. «TEXT NOT FOUND» ПОСЛЕ УДАЧНОЙ ПРАВКИ = ПРАВКА УЖЕ ПРИМЕНЕНА
См. §1 п.5. Прежде чем менять метод — прочитать файл и убедиться, какая форма на диске.
## 17. ФУНКЦИЯ «ЧТЕНИЕ» МОЖЕТ ПИСАТЬ — ПРОБА ИСПОРТИЛА ЖИВЫЕ НАСТРОЙКИ
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 18. (полный §18 — ref)
## 19. (полный §19 — ref)

## 20. POWERSHELL `-eq` НЕ РАЗЛИЧАЕТ РЕГИСТР → ПРАВКА ПРОПУСКАЕТСЯ
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 21. ЛОКАЛЬ ru-RU СТАВИТ ЗАПЯТУЮ В ДРОБНЫХ ЧИСЛАХ → ФАЙЛ ИСПОРЧЕН
$inv=[Globalization.CultureInfo]::InvariantCulture
$s = $v.ToString('0.000000e-00',$inv)    # -> "2.780000e-06"  (ТОЧКА)
Тот же капкан в `[double]::Parse()`: без `$inv` строка `2.78` разберётся как `278`.
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 22. `[string[]]` НЕ ИМЕЕТ `InsertRange`
`$arr = $t -split "`r`n"` даёт `string[]`; `InsertRange`/`.Add()`/`.RemoveAt()`/`.Insert()` есть только у `ArrayList`.
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 23. БИНАРНЫЕ ФАЙЛЫ Creo НЕЛЬЗЯ ПРАВИТЬ ТЕКСТОМ
`.frm.1`, `.prt`, `.asm`, `.drw` — только через Creo. Текстовые правки — `.mtl`, `.mat`, `.pro`, `.inf`, `.txt`, `.md`.
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 24. (полный §24 — ref)

## 25. ТРАНСПОРТ `run_commands`
1. Таймаут 30 с, `python -c` запрещён, `Test-Path` перед чтением созданного — `.clinerules` §4.5; §13 этого скилла.
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 26. ТЕРМИНАЛ: GIT-ХУКИ, `PYTHONPATH`, ЭКРАНИРОВАНИЕ
2. **`PYTHONPATH` в shell-хуках:** задавать явно в POSIX-форме — `export PYTHONPATH="/d/AI/repo:$PYTHONPATH"`.
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 27. МАТЕРИАЛЫ CREO: «МОЛЧАЛИВЫЙ ОТСЕВ» `.mtl`
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 28. (полный §28 — ref)

## 29. POWERSHELL 5.1: BOM, HEREDOC, `&` И ЛОМАЮЩИЕСЯ JSON (09.12.2026)
читаться (`Unexpected UTF-8 BOM`), smoke/версия упали. Лечение — только явный UTF-8 без BOM:
- **`python -c`** запрещён законом; для разведки БД/JSON — временный `.py` (см. §13).
- **`&` в аргументах** (`git status -- B&W`) ломает парсер; пути с `&` — только в одинарных кавычках:
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 30. POWERSHELL `-replace` С `\n` — ЛИТЕРАЛ, НЕ ПЕРЕНОС (09.12.2026)
`plm.js`). Для реального переноса:
- в PowerShell double-quoted: ``"a`nb"`` (backtick-n), не `"a\nb"`;
- после замены — `node --check` / `py_compile` и поиск литерала `\n`.
см. [ref](references/edit_grabli_console_and_powershell_ref.md)

## 35. Правка логики вьювера по эталонному снимку (19.12.2026)
см. [ref](references/edit_grabli_encoding_and_runtime_ref.md)

## 36. Попутный аудит (24.12.2026)
Фильтры выдачи (дом правила — `.clinerules` §4.12):
4. **Бюджет** — `min(6, 1 + число изменённых файлов + число разных паттернов)`.
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## 37. ПРЕФИКСНЫЕ КРОСС-ССЫЛКИ `§N` (25.12.2026)
Стандарт формата ссылок на разделы (резолвится `AUDIT_PROGRAMM\check\skills_check.py`):
- **на закон дома** — явный префикс `.clinerules §N` (напр. `.clinerules §4.13`).
- Плейсхолдеры (шаблоны, не ссылки) — `§N`, `§X`, `SKILL_X.md` — резолвер пропускает.
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

## РОДСТВЕННЫЕ СКИЛЛЫ
см. [ref](references/edit_grabli_editor_and_anchors_ref.md)

