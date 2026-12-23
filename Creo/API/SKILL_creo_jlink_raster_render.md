---
name: creo-jlink-raster-render
system: Creo
description: Use when: нужен РАСТР/рендер из Creo через J-Link — PNG/JPEG/TIFF из окна, DPI, альфа, фон, DisplayStyle (Shaded with Edges), скрытие датумов, экспорт чертежа в PDF. Что реально есть в `pfcasync.jar`, а чего нет.
when: рендер, raster, ExportRasterImage, PNG, альфа, DPI, фон, Shaded with Edges, DisplayStyle, display_planes, Model2D, View2D, SheetOwner, PDFExportInstructions, javap, pfcasync.jar
priority: critical
date: 22.12.2026
executor: Kilo
---
# J-Link РЕНДЕР/РАСТР: ВОЗМОЖНОСТИ API И КРАСНЫЕ ЛИНИИ (замер `javap` 22.12.2026)

Замер: `javap -cp <pfcasync.jar> com.ptc.pfc.<класс>` на **CREO13** (`D:\PTC\CREO13\Creo 13.4.1.0\Common Files\text\java\pfcasync.jar`, 1 207 728 Б) и на копии **CREO12** (`D:\AI\tools\agent\creo_export\pfcasync.jar`, 1 205 062 Б) — сигнатуры совпали. Закон — `.clinerules` (§3.2, §4.2); канал — `Creo\API\SKILL_creo_jlink_direct.md`; паспорт эталона PNG — `Prog\SKILL_prog_3d_viewer_edges.md` §16.

## 1. 🔴 Красная линия: PNG и альфы в J-Link НЕТ
- `pfcWindow.RasterType` — только `RASTER_BMP, RASTER_TIFF, RASTER_EPS, RASTER_JPEG` (PNG отсутствует).
- `pfcWindow.RasterDepth` — только `RASTERDEPTH_8, RASTERDEPTH_24` — **канала альфы нет**.
- `pfcWindow.DotsPerInch` — `RASTERDPI_100…600` — **1000 DPI недоступен**.
- Классов с фоном (`Background`) в jar нет — фон окна через API не задаётся.
- Итог (слово владельца 22.12.2026): J-Link пишет **TIFF/BMP @600 DPI**, Python (Pillow) **ключит фон в альфу, сохраняя белый RGB при `A=0`**, собирает холст `940×940` и ставит `pHYs = 39370` (1000 dpi). «Прозрачный PNG прямо из Creo» — невозможен.

## 2. Сигнатуры рендера (fresh `javap`)
```java
com.ptc.pfc.pfcWindow.Window:
  GetHeight/GetWidth, GetGraphicsAreaHeight/Width, GetScreenTransform()/SetScreenTransform(ScreenTransform),
  GetModel(), Clear(), Repaint(), Refresh(), Close(), Activate(), GetId()
  ExportRasterImage(String file, RasterImageExportInstructions instr)
com.ptc.pfc.pfcWindow.RasterImageExportInstructions:
  GetImageWidth()/SetImageWidth(double), GetImageHeight()/SetImageHeight(double),
  GetImageDepth()/SetImageDepth(RasterDepth), GetDotsPerInch()/SetDotsPerInch(DotsPerInch), GetRasterType()
create (pfcWindow.pfcWindow): Bitmap/TIFF/EPS/JPEGImageExportInstructions_Create(double h, double w)   // порядок h,w
com.ptc.pfc.pfcSession.BaseSession:
  ExportCurrentRasterImage(String, RasterImageExportInstructions), GetCurrentWindow()/SetCurrentWindow(),
  CreateModelWindow(Model), GetModelWindow(Model), ListWindows(), GetWindow(int), FlushCurrentWindow(),
  GetConfigOption/SetConfigOption/GetConfigOptionValues, LoadConfigFile
```
Кадр: `pfcBase.ScreenTransform` = `PanX, PanY, Zoom`; `pfcBase.pfcBase.ScreenTransform_Create(Double,Double,Double)`, `Transform3D_Create(Matrix3D)`, `MakeMatrixOrthonormal(Transform3D, double)`. Габарит: `pfcSolid.Solid.GetGeomOutline()` → `pfcBase.Outline3D` (набор `Point3D`). Ориентация: `pfcView.ViewOwner` (её реализует `pfcModel.Model`) — `RetrieveView(name)`, `GetView(name)`, `SaveView(name)`, `ListViews()`, `GetCurrentView()`, `GetCurrentViewTransform()/SetCurrentViewTransform(Transform3D)`, `CurrentViewRotate(CoordAxis, double)`; `pfcView.View` — `GetName()`, `GetIsCurrent()`, `GetTransform()/SetTransform()`, `Rotate()`, `Reset()`.

## 3. 🔴 Экспорт растра требует ГРАФИЧЕСКОГО сеанса
`ExportRasterImage` работает только с показанной моделью в окне: `pfcModel.Display()` обязателен, иначе `XToolkitNotDisplayed` (`CreoExport.java:221`; CREOSON `interface:export_image` — «модель должна быть показана», `DAVYDOVKA\SKILL_creo_davydovka_creoson_map.md:22`). Значит `-g:no_graphics` для рендера **не годится**: нужен GUI-инстанс (можно скрытый) или `AsyncConnection_Start("pro -i:rpc_input", ...)` с графикой; `Connect` требует активный J-Link-сервер и **одну лицензию** (`SKILL_creo_jlink_direct.md:58-65`). Скрытый запуск документирован (`vbug.pdf` стр. 28-29, живой прогон 19.09.2026) — `SKILL_creo_creoson_sessions_workdirs.md:157-166`.

## 4. DisplayStyle — только через чертёжный вид
`pfcBase.DisplayStyle`: `DISPSTYLE_DEFAULT, WIREFRAME, HIDDEN_LINE, NO_HIDDEN, SHADED, FOLLOW_ENVIRONMENT, SHADED_WITH_EDGES`.
Единственная точка управления — `pfcView2D.ViewDisplay`: `GetStyle()/SetStyle(DisplayStyle)`, `SetTangentStyle(TangentEdgeDisplayStyle)`, `SetCableStyle()`, `SetRemoveQuiltHiddenLines(boolean)`, `SetShowConceptModel(boolean)`.
У `pfcModel.Model`, `pfcSolid.Solid`, `pfcSession.Session` метода смены режима отображения **нет** (проверено `javap`) — для окна модели режим берётся из `config.pro` или UI-команды.

## 5. Датумы: не API, а опции/слои
Прямой команды «datum display off» в jar нет. Рычаги:
1) `config.pro` (справка CREO13, `creo_help_pma\russian\configuration_options\tip__datum_display_configuration_options.html`): `display_planes`, `display_plane_tags`, `display_axes`, `display_axis_tags`, `display_coord_sys`, `display_coord_sys_tags`, `display_points`, `display_point_tags`, `spin_center_display` — через `Session.SetConfigOption(...)`.
2) слои: `pfcLayer.Layer.SetStatus(DisplayStatus)` (`LAYER_NORMAL/LAYER_DISPLAY/LAYER_BLANK/LAYER_HIDDEN`) + `pfcView2D.View2D.SetLayerDisplayStatus(Layer, DisplayStatus)`.
3) `pfcModel.RenderExportInstructions` наследует `CoordSysExportInstructions` = «faceted, solid models (**without datums and surfaces**)» ⇒ RENDER-экспорт датумы не пишет по определению (сам интерфейс — пустой).

## 6. Чертежи, листы и PDF без ручной печати
- Чертёж = `pfcDrawing.Drawing extends pfcModel2D.Model2D`: `List2DViews()`, `GetViewByName(name)`, `CreateView(View2DCreateInstructions)`, `Regenerate()`, работа с размерами.
- `pfcView2D.View2D`: `GetName()`, `GetScale()/SetScale(double)`, `GetDisplay()`, `GetTransform()`, `GetOutline()`, `GetSheetNumber()`, `GetLayerDisplayStatus/SetLayerDisplayStatus`, `GetIsBackground()`, `GetSimpRep()`, `Regenerate()`.
- Листы: `pfcSheet.SheetOwner` — `GetNumberOfSheets()`, `GetCurrentSheetNumber()`, `GetSheetData(int)`, `GetSheetInfo(int)` (размер/ориентация/единицы), `GetSheetTransform(int)`, `GetSheetScale(int, Model)`, `RegenerateSheet(int)`, `GetSheetFormat(int)`, `GetSheetBackgroundView(int)`.
- PDF: `model.Export(путь, pfcExport.PDFExportInstructions_Create())`, модель обязана быть `Display()`; опции — `PDFOption_Create()` + `pfcExport.PDFOptions` (`PDFOption.GetOptionValue()/SetOptionValue(pfcArgument.ArgValue)`, `GetOptionType()/SetOptionType`), типы: `PDFOPT_FONT_STROKE, PDFOPT_COLOR_DEPTH, PDFOPT_HIDDENLINE_MODE, PDFOPT_SEARCHABLE_TEXT, PDFOPT_RASTER_DPI, PDFOPT_LAUNCH_VIEWER, PDFOPT_LAYER_MODE, PDFOPT_PARAM_MODE, PDFOPT_HYPERLINKS, PDFOPT_BOOKMARK_ZONES/BOOKMARK_VIEWS/BOOKMARK_SHEETS/BOOKMARK_FLAG_NOTES, PDFOPT_TITLE` (полный перечень — `javap com.ptc.pfc.pfcExport.PDFOptionType`). `PDFOPT_RASTER_DPI` — единственный легальный путь к high-DPI PDF-странице; DXF/DWG/2D-форматы требуют чертёж, на детали дают `XToolkitGeneralError` (`README_jlink_direct.md:102`).
- Разнесёнка в видах: `GeneralViewCreateInstructions.GetExploded()/SetExploded(Boolean)` (для **создания** вида) + `ModelItemType.ITEM_EXPLODED_STATE` + `pfcAssembly.ExplodedState.Activate()` + `Explode()/UnExplode()/GetIsExploded()`. У существующего `View2D` метода выбора состояния разнесёнки **нет** (проверено `javap`); исключение `XToolkitCreateViewBadExplode` существует. CREOSON `view:activate` display-состояния не активирует (`SKILL_creo_jlink_direct.md:76-77`).

## 7. Правило модуля `creo_render` (утверждено владельцем 22.12.2026)
1) Источник рендера — чертёж `<артикул>-jpeg.drw` из папки каталога; каталожные PDF — `<шифр>-rus/eng.drw`.
2) `ViewDisplay.SetStyle(DISPSTYLE_SHADED_WITH_EDGES)` + состояние `JPEG` (0 % и 100 %).
3) Экспорт окна/вида → TIFF/BMP @600 DPI (PNG в API нет).
4) Пост-обработка Pillow: ключинг фона в альфу (белый RGB сохраняется при `A=0`), холст `940×940`, центрирование объекта, **защитное поле ≥ 32 px (≈3.5 %)** — деталь не должна касаться края, `pHYs=39370`.
5) Имя результата — `<артикул>-jpegN.png`; сверка с паспортом `Prog\SKILL_prog_3d_viewer_edges.md` §16.
6) Эксперименты — только `D:\AI\PROBA`; `Z:` — только чтение (`§4.2`).

## 9. ЖИВОЙ ПРОГОН 22.12.2026 — модуль `D:\AI\tools\agent\creo_render` (ФАКТ)
- Запуск: GUI-Creo **скрыто** `parametric.exe -i:rpc_input` (без `-g:no_graphics`), start-in `Z:\PTC\CREO-START\START-STD`;
  `xtop` живой → растр работает. Скрытый старт — `Creo\INFRA\SKILL_creo_creostart_fleet.md`.
- Единицы: `TIFFImageExportInstructions_Create(double W, double H)` — **порядок (W,H)**, дюймы
  (дока CREO13 `c-pfcWindow-RasterImageExportInstructions.html`); 1.5667″ @ `RASTERDPI_600` → **940×940 px**.
  Запись «(h,w)» в §2 выше — устаревшая, верить доке.
- `Window.GetWidth/GetHeight` — нормированные 0..1, не пиксели.
- Фон окна Creo — **вертикальный градиент** (замер: `(0,92,154)` сверху → `(0,17,49)` снизу), не белый.
  Ключинг «белого» даёт ложную маску (fill 80–87 %); правильный ключ — по цвету кромки строки:
  `render_post.py` берёт среднее левого/правого пикселя каждой строки и снимает пиксели в допуске 22.
- `Explode()/UnExplode()` на сборке пишут два TIFF (собранный/разнесённый); `UnExplode` может дать
  `XToolkitNoChange` — это норма (уже собран).
- Пилот `DF-401-002` (23-1017gri.asm): PNG 940×940 RGBA, поля 50/50/50/50, объект 840×494 (собранный),
  840×735 при развороте вида `Z 90°` (разнесённый, золото 8.62 % против эталонных 7.99 %).
  Канон камеры (`up=[0,0,-1] az=90 el=30`) ещё не подобран: эталон jpeg1 — 808×840 (вертикальный),
  наш — горизонтальный; следующий шаг — `CurrentViewRotate` в нужной последовательности.
- Модуль: `CreoRender.java` (`base|exploded|both`, доп. аргументы `X|Y|Z угол`), `creo_render.bat`,
  `render_post.py` (`--margin`, `--compare`). Требует ОДНУ лицензию (второй GUI-Creo не поднимать).

## 10. СОХРАНЁННЫЕ ВИДЫ CREO — ЗАМЕР 22.12.2026 (пилот 23-1017GRI)
- Сборка `23-1017gri.asm`: **12 сохранённых видов** — `1, 2, BACK, BOTTOM, DEFAULT, FRONT, INVERT, JPEG, KATALOG, LEFT, RIGHT, TOP`;
  `GetCurrentView()=null` (вид не из списка), текущая матрица — рабочая камера окна.
- Матрицы (3×4, масштаб ~1.235 у ортопроекций; Z-ось = направление взгляда, строки — оси вида):
  - `JPEG`: X[1.2804 0.2300 -0.4705], Y[0.5238 -0.5572 1.1528], Z[0.0022 -1.2451 -0.6028] → азимут ≈10°, наклон ≈26° (похоже на эталонный кадр).
  - `KATALOG`: X[1.4716 0.0114 -0.3497], Y[0.3470 -0.2436 1.4520], Z[-0.0453 -1.4928 -0.2396] → почти горизонтальный (наклон ≈9°).
  - `DEFAULT`: Z[-0.2989 -0.9674 0.7071]; `INVERT`: Z[0, -1.4155, 0]; `FRONT`: Z=[0,0,1.235]; `TOP`: Z=[0,-1.235,0].
  - Плоский канон `up=[0,0,-1] az=90 el=30` ни одному сохранённому виду не равен — для кадра 1:1 надо либо активировать `JPEG`, либо докрутить `CurrentViewRotate`.
- Чертёж `23-1017gri-jpeg.drw`: 1 лист, **1 вид `new_view_1`, масштаб 0.5** (матрица вида — отдельная, из `View2D.GetTransform()`).
- Вывод: заводской кадр `1:1` вероятнее всего = вид `JPEG` (или `KATALOG`) на сборке; активация вида/состояния — отдельное решение (владелец утверждает до правки `creo_render`).

## 11. ЧТО J-LINK ДАЁТ/НЕ ДАЁТ ДЛЯ ПИКСЕЛЬНОГО КАДРА (замер 22.12.2026, справка D:)
- `Session.SetConfigOption("display","SHADED")` принимается, но у **модельного** окна стиль всё равно рисуется как
  `HIDDENVIS` (внутренние линии видны); `shade_with` — про datum-кривые (`to_control_shading_quality.html:45`),
  `EDGES` отвергается; рёбра при shade рисуются всегда (`system_colors\default.scl:21` `SYSTEM_SHADED_EDGE_COLOR`).
- **`DISPSTYLE_SHADED_WITH_EDGES` есть только у `pfcView2D.ViewDisplay.SetStyle`** (`Drawing_View_Display_Information.html:66`);
  у модели `SetStyle` в J-Link нет (javap `pfcModel.Model`).
- `SetCurrentViewTransform`/`RetrieveView("JPEG")` на сборке → `XToolkitBadInputs`/`XToolkitGeneralError`
  (камеру по сохранённому виду не поставить); `CurrentViewRotate(CoordAxis,deg)` работает — только подбор.
- Слои: `Layer.GetStatus/SetStatus(LAYER_NORMAL|DISPLAY|BLANK|HIDDEN)`, `ListItems`; `GetDisplayStatus` нет.
  У 23-1017GRI слоёв всего 2 (`AXES`, `PLANES`, оба NORMAL) — жёлтые технологические надписи это **3D-аннотации**,
  для них J-Link-опции `display_annotations`/`display_notes` дают `XToolkitNotFound` (опции нет в Creo 13).
- Экспорт окна чертежа (`Window.ExportRasterImage` на `Model2D`) → `XToolkitGeneralError` (не поддержан),
  хотя модель из окна экспортируется. `Window.Activate()` на чертёжном окне → `XToolkitBadContext`.
- Вывод: прозрачный кадр с модели получается, но **чистый «shaded+edges» без аннотаций и с камерой завода**
  через J-Link напрямую не гарантируется; рабочий обход — камера подбором `CurrentViewRotate` + сверка с заводским
  PNG (mask/IoU), либо рендер вида чертежа после решения экспорта (открытый вопрос).
- **CREOSON для рендера/состояний не использовать** (слово владельца 22.12.2026).

## 12. РЕГЛАМЕНТ РЕНДЕРОВ (периодический цикл, слово владельца 22.12.2026)
- **Вход:** сборка последней существующей ревизии (`.asm.N`) + сохранённые состояния (`JPEG`, `KATALOG`, `RAZN`);
  вид/стиль — из `<артикул>-jpeg.drw` (`DISPSTYLE_SHADED_WITH_EDGES`), скрытые слои оставляем скрытыми.
- **Выход:** `<CATALOG_NUMBER>-jpeg1.png` (собранный 0 %), `-jpeg2.png` (разнесённый 100 %), при необходимости `-jpeg3.png`;
  **940×940 RGBA**, `pHYs=39370`, поля ≥36 px (сетка сайта режет `cover`).
- **Инструменты:** GUI-Creo скрыто (`-i:rpc_input`), TIFF @600 DPI (1.5667″=940 px), ключинг фона flood-fill от кромки,
  постобработка `D:\AI\tools\agent\creo_render\render_post.py`.
- **Камера:** `SetCurrentViewTransform`/`RetrieveView` в J-Link не работают — кадр берём из вида чертежа либо подбором
  `CurrentViewRotate`; эталон сравнения — заводские PNG (маска/поля/заливка).
- **Контроль:** `render_post.py --compare` (поля/объект/заливка/золото); расхождение формы — проверять ревизию модели
  (`revision_gap.py`), а не «чинить» 3D.
- **Темп:** пачки по направлениям (3 примера на направление) в `D:\AI\tmp\review_*` для сравнения владельцем.
- **Обновление:** любые новые факты (опции, ошибки, единицы) сразу сюда (правило №9), код — после правила.

### ЖИВЫЕ ФАКТЫ 23.12.2026 (DeepSeek-батл, проверено на ChM-401-001/002)
- **Рёбра включаются значением `display` без подчёркиваний: `shadewithedges`** (SetConfigOption до Display; `SHADED_WITH_EDGES`/`shaded_with_edges` не работают). Fallback: `RunMacro("~ Command `ProCmdEnvShadedEdges` 1;")` — работает.
- Качество: рендер в **2× (1880 px при 600 DPI)** и `shade_quality=10`; пост — даунскейл в 940 (суперсэмплинг).
- Ключинг фона: только «синеватые» пиксели (`b-r >= 15`) в допуске 40 по линии градиента; прозрачным ставим тёмный RGB `(60,64,72)`; bbox — по alpha>24 (иначе фон-ореол растягивает кадр).
- Рёбра Creo рисует светлыми — перекрашиваем пиксели >200 внутри alpha в `(45,48,55)` (это перекраска существующих рёбер, не дорисовка).
- **AO/мягкие тени (совет DeepSeek, проверено):** `enable_ambient_occlusion yes` принимается, но на окно модели не влияет — AO есть только в GUI PhotoRender/Render Studio; J-Link-API фотореалистичного рендера нет. `Window.Refit()` в javap Creo 13 отсутствует — совет не подтверждён.
- Разнесёнка: активировать сохранённое состояние `R1`/`RAZN` (ExplodedState.Activate), иначе `Explode()` даёт свою дистанцию; при разнесёнке остаётся артефакт кадра (лишняя линия/смещение в TIFF) — открытый вопрос.

## 8. Связи (что меняет решение здесь)
- `Creo\API\SKILL_creo_jlink_direct.md` — Connect/Start, лицензии, `ITEM_EXPLODED_STATE`, грабли `XUnknownModelExtension`.
- `Prog\SKILL_prog_3d_viewer_edges.md` §12/§16 — канон кадра (`up=[0,0,-1]`, `az=90 el=30`) и паспорт эталонного PNG, по которому сверяется приёмка.
- `Creo\CREOSON\SKILL_creo_creoson_sessions_workdirs.md` — скрытый запуск и признаки процесса.
- `Creo\DOCS\SKILL_creo_docs_map.md` — где лежит справка CREO13 (опции конфигурирования).
- `CORE\SKILL_core_grabli_general.md` §173 — `os.path.splitext` вместо `name.lower()`.
