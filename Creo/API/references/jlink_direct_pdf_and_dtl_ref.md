# SKILL_creo_jlink_direct (reference)

> Нарезка F-3 (проход 5, 27.12.2026): main [SKILL_creo_jlink_direct.md](../SKILL_creo_jlink_direct.md) — оглавление и якоря; сюда перенесено дословно: «PDF ИЗ ЧЕРТЕЖА»–«РУТИНА «PDF РЯДОМ С ЧЕРТЕЖОМ»».
## PDF ИЗ ЧЕРТЕЖА — ГЛАВНАЯ РУТИНА ДОМА (проверено живьём 23.09.2026)
```java
s.ChangeDirectory("D:\\AI\\PROBA\\drw_pdf");                        // 1) папка чертежа (его деталь рядом)
Model d = s.RetrieveModel(pfcModel.ModelDescriptor_CreateFromFileName(
        "D:\\AI\\PROBA\\drw_pdf\\knockout_1.drw"));                  // 2) чертёж по полному пути
d.Display();                                                        // 3) ОБЯЗАТЕЛЬНО показать
d.Export(out + "knockout_1.pdf", pfcExport.PDFExportInstructions_Create());   // ✓ 26 276 б
```
Живой вывод: `cd=D:\AI\PROBA\drw_pdf\`, `model=knockout_1.drw fullname=KNOCKOUT_1`, `displayed`, *(исторический пример, файла может не быть)*
`OK knockout_1.pdf 26276 bytes`, `EXPORT OK` (файл `%PDF-1.7`).

**Три условия, иначе отказ:**
- **чертёж** (не деталь): на детали `pfcExceptions$XToolkitInvalidType`;
- **рабочая папка = папка чертежа** (иначе его деталь не найдётся);
- **`Model.Display()`** до экспорта: без показа — `pfcExceptions$XToolkitNotDisplayed`.

**Сверка с домашней рутиной:** CREOSON `interface:export_pdf`
(`creo:cd` → `file:open` (display) → `export_pdf{file, filename, dirname, use_drawing_settings:true}`)
дал `knockout_1_creoson.pdf` **26 262 б** против JLINK **26 276 б** — оба `%PDF-1.7`.
Разница от `use_drawing_settings` (у CREOSON: Font Stroke = Stroke All Fonts, Color Depth = Grayscale).

**Тонкая настройка (JLINK):** `PDFExportInstructions.SetOptions(PDFOptions)` — список
`PDFOption{GetOptionType(), GetOptionValue()}`; типы `PDFOptionType`:
`PDFOPT_SHEET_RANGE`, `PDFOPT_SHEETS`, `PDFOPT_FONT_STROKE`, `PDFOPT_COLOR_DEPTH`, `PDFOPT_HIDDENLINE_MODE`,
`PDFOPT_SEARCHABLE_TEXT`, `PDFOPT_RASTER_DPI`, `PDFOPT_LAYER_MODE`, `PDFOPT_PARAM_MODE`, `PDFOPT_HYPERLINKS`,
`PDFOPT_BOOKMARK_ZONES/VIEWS/SHEETS/FLAG_NOTES`, `PDFOPT_TITLE/AUTHOR/SUBJECT/KEYWORDS`,
`PDFOPT_PASSWORD_TO_OPEN`, `PDFOPT_MASTER_PASSWORD`, `PDFOPT_RESTRICT_OPERATIONS`; плюс `SetProfilePath(...)`.
Ещё по теме: `pfcBaseSession.ChangeDirectory(String)`, `GetCurrentDirectory()`,
`ListFiles(dir, FileListOpt, mask)`, `CreateModelWindow(Model)`, `Model.DisplayInNewWindow()`.

## НАСТРОЙКА ПРАВИЛЬНОГО PDF — КОНФИГ ДОМА (проверено 23.09.2026)
PDF «по-домашнему» = форматки + стандарт оформления + перья принтера. Всё это задаётся `config.pro`:
| Опция | Значение дома | Зачем |
|---|---|---|
| `pro_format_dir` | `Z:\PTC\CREO-START\НАСТРОЙКИ\ФОРМАТЫ\` | **форматки** (163 файла `a0…a4.frm`) |
| `drawing_setup_file` | `…\НАСТРОЙКИ\configs/MY_ESKD.dtl` | стандарт оформления чертежа (ЕСКД) |
| `format_setup_file` | `…\configs/MY_ESKD.dtl` (в живой сессии — `dwgform.dtl`) | настройки формата |
| `pro_dtl_setup_dir` | `…\НАСТРОЙКИ\configs\` | папка `.dtl` |
| `pen_table_file` | `…\НАСТРОЙКА_ПРИНТЕРА/table.pnt` | **перья/толщины линий для печати и PDF** |
| `pro_plot_config_dir` | `…\НАСТРОЙКА_ПРИНТЕРА\` | папка конфигураций печати |
| `pdf_use_pentable`, `use_8_plotter_pens` | `yes`, `yes` | применять таблицу перьев в PDF |
| `pro_table_dir`, `start_model_dir`, `pro_symbol_dir`, `pro_group_dir`, `pro_material_dir`, `tolerance_table_dir`, `pro_sheet_met_dir`, `mfg_template_dir` | `…\НАСТРОЙКИ\…` | таблицы, шаблоны, символы, UDF, материалы, допуски, гибка, техпроцессы |
| `template_solidpart` / `template_designasm` / `template_drawing` | `…\ШАБЛОНЫ\mm_part.prt` / `sborka_mm.asm` / `c_drawing.drw` | стартовые шаблоны |
Боевой файл: `Z:\PTC\CREO-START\START-STD\config.pro` (17 125 б; копия в `START-Config\config.pro`).
**Старт Creo должен быть из папки с этим конфигом** (`START-STD`, скрипт `Z:\PTC\CREO-START\START-STD\CREO-START.bat`).
⚠️ У локального старта `D:\PTC\CREO-LOCAL-SETUP\CREO-LOCAL-START\config.pro` (12 761 б) этих строк **НЕТ** —
Creo оттуда даст PDF без форматок и перьев (`pro_format_dir`/`drawing_setup_file`/`pen_table_file` пусты).

**Как проверить/починить у ЖИВОЙ сессии** (загрузки файла в API нет — только по одной опции):
```
creo_pdf.bat config-read                 # что реально загружено (JLINK GetConfigOption)
creo_pdf.bat config-load "Z:\PTC\CREO-START\START-STD\config.pro"   # применить опции дома (SetConfigOption)
```
Снято живьём 23.09.2026: сессия с cwd `Z:\PTC\CREO-START\START-STD\` **уже имеет** дом: `pro_format_dir`=ФОРМАТЫ,
`drawing_setup_file`=`…configs/MY_ESKD.dtl`, `pen_table_file`=`…/table.pnt`, `pdf_use_pentable=YES`.
Отличие от файла — только `format_setup_file` (в сессии `dwgform.dtl`).

**`format_setup_file` против `drawing_setup_file`** (важно понимать): `format_setup_file` задаёт настройки,
которые **зашиты в саму форматку** (внутренний `dwgform.dtl`) и применяются, когда форматка подгружается
или создаётся; `drawing_setup_file` (= `MY_ESKD.dtl`) применяется **к чертежу** (тексты, стрелки, допуски)
и обновляется при работе с чертежом. Поэтому «обновить настройки MY_ESKD.dtl в готовом чертеже» и
«настройки внутри форматки» — две разные операции, и в PDF видно результат обеих.

## DETAIL-ОПЦИИ ЧЕРТЕЖА (.dtl): ЧТО МОЖЕТ JLINK — ПРОВЕРЕНО 23.09.2026

Вопрос: можно ли программой прочитать/дописать настройки чертежа (detail-опции) и сохранить их в `.drw`?
Ответ по фактам API (перебран весь `pfcasync.jar`, живой Creo 12):

| Что искали | Что есть на самом деле | Вывод |
|---|---|---|
| классы `*Option` для чертежа | `pfcExport$PDFOption`, `LayerExportOptions`, `DrawingCreateOptions`, `pfcSession$RetrieveModelOptions` | detail-опций чертежа в JLink НЕТ |
| `pfcDrawing.Drawing` | только размеры (`IsDimensionAssociative`, `SetDimensionLocation`, `EraseDimension`…) + наследует `Model2D` | ни чтения, ни записи `.dtl` |
| `Model.Import(path, instructions)` | это 3D-интерфейсы (STEP/IGES и т.п.) | не про `.dtl` |
| `Session.GetConfigOption` / `SetConfigOption` | это опции **config.pro**, а не detail-набор | detail-набор недоступен |
| выполнить запись mapkey из API | в jar нет ни одного класса/метода `Mapkey` | записать опции mapkey'ем нельзя |

**Итог:** JLink не умеет ни читать, ни писать detail-опции чертежа. Это умеет только C-API TOOLKIT
(`ProMdlDetailOptionSet` и родственные; у нас есть protoolkit + `creo_help_pma`), то есть отдельная
C-программа, а не JLink.

**Почему PDF-рутина дома всё равно работает:** оформление приходит в чертёж **из сессии** —
`drawing_setup_file = …\НАСТРОЙКИ\configs/MY_ESKD.dtl` применяется к открытому чертежу (тексты, стрелки,
допуски), а `format_setup_file` — к самой форматке. Поэтому правильный путь: печатать PDF из Creo,
**запущенного из папки боевого `config.pro`** (так и делает `creo_pdf`, см. `creo-find`/`creo-start`),
а не «починить каждый готовый `.drw`». Проверка настроек живой сессии — `creo_pdf.bat config-read`.

**Как программа сама узнаёт каталог Creo** — режим `config-find`:
```
creo_pdf.bat config-find
cwd сессии: Z:\PTC\CREO-START\START-STD\
  ЕСТЬ  17125 б   Z:\PTC\CREO-START\START-STD\config.pro     ← боевой (папка старта Creo)
  нет           %USERPROFILE%\config.pro
  нет           D:\PTC\CREO12\Creo 12.4.2.0\text\config.pro
```
Логика: рабочая папка живой сессии (= где Creo стартовал, там его `config.pro`) → профиль пользователя →
loadpoint Creo, вычисленный из `java.library.path` (`…\Common Files\x86e_win64\lib` → вверх два уровня).

**А если сессии нет?** Режим `config-scan` ищет `config.pro` по известным местам дома **без Creo**
и сам помечает, какой годен для PDF (проверено 23.09.2026):
```
  БОЕВОЙ (годен для PDF)  17125 б   Z:\PTC\CREO-START\START-STD\config.pro
  БОЕВОЙ (годен для PDF)  17125 б   Z:\PTC\CREO-START\START-Config\config.pro
  БОЕВОЙ (годен для PDF)  17002 б   Z:\PTC\CREO-START\START-Config\lokal для Сергея\config.pro
  есть, но БЕЗ домашних путей  12761 б   D:\PTC\CREO-LOCAL-SETUP\CREO-LOCAL-START\config.pro
стартовые скрипты Creo:  ЕСТЬ Z:\PTC\CREO-START\START-STD\CREO-START.bat
```
**Нужна ли живая сессия для PDF? Да.** JLINK подключается к **уже запущенному** Creo.
**Как поднять Creo ШТАТНО (без домашнего бата):** домашний `CREO-START.bat` делает ровно `cd /d START-STD`
и `start parametric.exe` — **без ключей**. Значит достаточно запустить `parametric.exe` с **рабочей папкой =
папка боевого `config.pro`**: Creo читает `config.pro` из рабочей папки, оттуда приходят форматки,
`MY_ESKD.dtl`, `table.pnt`. Путь установки берётся из реестра Windows:
`HKLM\SOFTWARE\PTC\PTC Creo Parametric\<версия>` → `InstallDir` + `CommonFilesLocation`
(проверено 23.09.2026: `InstallDir = D:\PTC\CREO12\Creo 12.4.2.0\Parametric` → `…\bin\parametric.exe`).
Команды движка: `creo_pdf.bat creo-find` (найти установку) и `creo_pdf.bat creo-start [config.pro] [--dry]`
(запустить штатно; `--dry` — показать команду без запуска). В окне — кнопки «Найти Creo (реестр)»
и «Запустить Creo (штатно)». **Домашний `CREO-START.bat` для этого больше не нужен.**
**«Лимит»** — потолок числа чертежей, которые движок возьмёт в работу за прогон (и в отчёте `scan`,
и в `export`); страховка от многочасового прогона по большой ветке; **0 = без ограничения**.

**ОКНО для рук** (`D:\AI\tools\agent\creo_pdf\creo_pdf_gui.bat`): поля «Путь к config.pro» (с `Обзор…`,
кнопками «Из сессии» и «Применить к Creo») и «Папка проверки» (с `Обзор…`), кнопки `СКАН (отчёт)`,
`СОЗДАТЬ / ОБНОВИТЬ PDF` + лимит, `СТОП`, живой лог и итоговая строка. Обход — **по всем подпапкам**.
Приёмка 23.09.2026: `Z:\PTC\Work\000_01 Пользовательские изделия` (с подпапками) → 41 чертёж,
ок 31, **нет PDF 7, устарели 3**; после `pdf` на `mt150112` — пара стала свежей (195 157 б, `%PDF-1.7`).

## РУТИНА «PDF РЯДОМ С ЧЕРТЕЖОМ» (проверено на боевой папке)
Правило дома: рядом с `X.drw[.N]` лежит `X.pdf` **той же папки**; если PDF нет или он **старше** чертежа → обновить.
Масштаб (из `harvest.db`, таблица `pairs`): 24 607 пар, из них **8 687 помечены «устарел»**.
Проверка 23.09.2026: папка `Z:\PTC\Work\000_01 Пользовательские изделия\Болты Винты` — 6 чертежей,
5 в порядке, 1 устарел (`mt150112.pdf` старше `.drw` на 37 с); после экспорта — 6 из 6 в порядке.
**Инструмент:** `D:\AI\tools\agent\creo_pdf\creo_pdf.bat`
```
creo_pdf.bat scan   <папка>              # отчёт (Creo НЕ нужен) — где нет PDF / PDF старше
creo_pdf.bat export <папка> [лимит]      # создать недостающие/устаревшие (нужен живой Creo)
creo_pdf.bat pdf    <папка> <имя> [out]  # один чертёж
creo_pdf.bat config-read [config.pro] | config-load <config.pro>
```
Внутри: `ChangeDirectory(папка)` → `ModelDescriptor_Create(MDL_DRAWING, имя)` → `Display()` →
`Export(<имя>.pdf, PDFExportInstructions_Create())` → **cwd возвращается назад**. Код — `CreoPdf.java` (JLINK).
В агенте это инструменты **`creo_pdf_scan`** (чтение) и **`creo_pdf_export`** (под щитом согласования).

**Сборочные чертежи и уборка (проверено 23.09.2026, живой прогон «000_05 Приспособления»: 90 чертежей, 16 PDF):**
- **Сборочный чертёж** (`X.drw` при наличии `X.asm`) по имени не открывается — `pfcExceptions$XToolkitNotFound`.
  Лечение: **сначала поднять сборку** `RetrieveModel(ModelDescriptor_Create(MDL_ASSEMBLY, "X"))`, затем чертёж —
  после этого `plshaiba-4` и `plshaiba-5` дали `PDF OK` (итог: 0 ошибок вместо 3).
- Варианты `ModelDescriptor_CreateFromFileName` НЕ помогают: `XToolkitNotFound` / `XInvalidFileName` /
  `XUnknownModelExtension` (версионный `.drw.1` не принимается вовсе).
- **Уборка:** после экспорта чертёж убирается из сессии (`Model.Erase()`) — окна Creo не копятся;
  если чертёж был в сессии ДО прогона, он не трогается.
- **Просмотрщик PDF:** опция `PDFOPT_LAUNCH_VIEWER` (`PDFOption` + `pfcArgument.CreateBoolArgValue`) —
  по галочке «открывать PDF»; без галочки ничего не открывается.
- **Логи и перенос:** `creo_pdf\last_run_log.txt` + `creo_pdf\logs\run_<дата>_<время>.txt`;
  папка `creo_pdf` портативна (движок, jar, настройки `gui_settings.json`, логи — всё внутри).

