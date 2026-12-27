# SKILL_pdf_routine (reference)

> Нарезка F-3 (проход 6, 27.12.2026): main [SKILL_pdf_routine.md](../SKILL_pdf_routine.md) — оглавление и якоря; сюда перенесено дословно (фактически: §1–§3).

## 1. ПРАВИЛО
Рядом с чертежом `<имя>.drw[.N]` должен лежать **`<имя>.pdf` той же папки** и быть **не старше** чертежа.
Нет PDF или PDF старее — обновить. Обход — по **всем подпапкам** выбранной папки.
Масштаб дома: в базе агента **24 607 пар** чертёж↔PDF, из них **8 687 «устарел»**.

## 2. ТРИ УСЛОВИЯ PDF (каждое проверено отказом)
| Условие | Ошибка при нарушении |
|---|---|
| модель — **чертёж**, не деталь | `pfcExceptions$XToolkitInvalidType` |
| рабочая папка Creo = папка чертежа | деталь чертежа не находится |
| **`Model.Display()`** до экспорта | `pfcExceptions$XToolkitNotDisplayed` |

**Сборочный чертёж** (`X.drw` при наличии `X.asm`) по имени не открывается — `XToolkitNotFound`;
лечение: **сначала поднять сборку** `RetrieveModel(MDL_ASSEMBLY, "X")`, затем чертёж (проверено: 0 ошибок).
`ModelDescriptor_CreateFromFileName` тут НЕ помогает (`XToolkitNotFound` / `XInvalidFileName` /
`XUnknownModelExtension` — версионный `.drw.1` не принимается).

## 3. ЧТО ДАЁТ «ПРАВИЛЬНЫЙ» PDF — КОНФИГ ДОМА
| Опция `config.pro` | Значение |
|---|---|
| `pro_format_dir` | `Z:\PTC\CREO-START\НАСТРОЙКИ\ФОРМАТЫ\` (163 форматки `a0…a4.frm`) |
| `drawing_setup_file` | `…\НАСТРОЙКИ\configs\MY_ESKD.dtl` — оформление чертежа (ЕСКД) |
| `format_setup_file` | `…\configs\MY_ESKD.dtl` в файле; в живой сессии встречается `dwgform.dtl` (настройки внутри форматки) |
| `pen_table_file` | `…\НАСТРОЙКА_ПРИНТЕРА\table.pnt` — перья/толщины линий |
| `pro_plot_config_dir` | `…\НАСТРОЙКА_ПРИНТЕРА\` |
| `pdf_use_pentable`, `use_8_plotter_pens` | `yes`, `yes` |
Боевой файл — `Z:\PTC\CREO-START\START-STD\config.pro`; Creo должен стартовать **с этой рабочей папкой**
(читает `config.pro` из рабочей папки). Локальный `D:\PTC\CREO-LOCAL-SETUP\CREO-LOCAL-START\config.pro`
этих строк **не содержит** → PDF выйдет без форматок и перьев.
