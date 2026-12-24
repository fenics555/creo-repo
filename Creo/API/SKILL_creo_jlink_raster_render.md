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
- Разнесёнка: `ExplodedState.Activate` у части узлов даёт **zero_deltas** (`Assembly.GetIsExploded()=false`, кадр = собранному). Рабочий путь — `Explode()`; активация состояния — только по явному `CREO_STATE`.

### ЖИВЫЕ ФАКТЫ 23.12.2026 — ЭТАП 1 (артефакт разнесёнки закрыт)
- **Артефакт «лишняя линия/пустая рамка + смещение» = СКРЫТОЕ окно Creo.** Сессия, запущенная с `-WindowStyle Hidden`, рендерит TIFF с пустой UI-рамкой (~385×25 px в оконных координатах) и смещением модели; рамка не зависит от модели (одинаковые координаты у `VGM_1383_00` и `VGM-1381-00-SB`).
- **Правило: растровый рендер — только из ВИДИМОГО окна Creo.** Скрытое окно стандартно не показывается: `ShowWindowAsync(1/3/9/5)` возвращает `True`, но `IsWindowVisible=False`; синхронный `SetWindowPos` вешает вызов (GUI-поток не прокачивает сообщения). Лечение — закрыть такой Creo **по PID** и стартовать видимый `-i:rpc_input`.
- `Window.Clear() + m.Display() + Window.Repaint()` кадр **НЕ меняет**: MD5 совпал при `CREO_REDRAW=on/none`, `CREO_REFIT=none`, `Session.ExportCurrentRasterImage` vs `Window.ExportRasterImage` — как лечение артефакта не работает.
- Дефолтное состояние разнесения (`Assembly.GetDefaultExplodedState()`) у `VGM_1383_00` тоже zero_deltas (`GetIsExploded()=false`); `Activate()` + затем `Explode()` даёт кривой кадр (части в углах, обрезка) — как основной путь не использовать.
- Порядок в коде: сброс кадра (если нужен) — ДО активации состояния (Display пересоздаёт окно и сбрасывает exploded-вид); по умолчанию `Explode()`; после активации проверять `GetIsExploded()` и добивать `Explode()`.
- Env модуля `creo_render`: `CREO_MODEL_DIR` (кириллическая рабочая папка без кириллицы в аргументах консоли), `CREO_REDRAW` (on/none), `CREO_REFIT` (on/none), `CREO_EXPORT` (window/session), `CREO_STATE` (имя состояния только явно; `explode`/пусто = `Explode()`).
- **Ключинг фона (провал и фикс 23.12.2026):** глобальный цветовой тест (`b−r≥15` по всей площади) **подрезает светлые грани модели** (видно на `ChM-401-001-jpeg2` — «откусанные» кромки). Правильно: фон = пиксели, **связанные с краем кадра** (заливка от границ), плюс строгий срез замкнутых «карманов» `d≤24` до линии градиента — замер: у модели нет пикселей с `d≤24` (мин ≈52), у фона в карманах `d≤8..24`; срез безопасен. Полупрозрачный «пояс» не применять — даёт серую вуаль и раздувает bbox. `ImageDraw.floodfill` в Pillow 13 по mode `"L"` **не работает** (проверено) — маску заливать в RGB.
- Чистые эталонные кадры: `D:\AI\tmp\render_test_stage1\run13\jpeg1/jpeg2.png` (bbox 868×810 собранный / 533×868 разнесённый, поля 36).

## 8. Связи (что меняет решение здесь)
- `Creo\API\SKILL_creo_jlink_direct.md` — Connect/Start, лицензии, `ITEM_EXPLODED_STATE`, грабли `XUnknownModelExtension`.
- `Prog\SKILL_prog_3d_viewer_edges.md` §12/§16 — канон кадра (`up=[0,0,-1]`, `az=90 el=30`) и паспорт эталонного PNG, по которому сверяется приёмка.
- `Creo\CREOSON\SKILL_creo_creoson_sessions_workdirs.md` — скрытый запуск и признаки процесса.
- `Creo\DOCS\SKILL_creo_docs_map.md` — где лежит справка CREO13 (опции конфигурирования).
- `CORE\SKILL_core_grabli_general.md` §173 — `os.path.splitext` вместо `name.lower()`.

## АЛГОРИТМ A0-PNG ДЛЯ КАРТОЧЕК (23.12.2026, слово владельца: описать так, чтобы любая модель повторила)
1. Экспорт в Creo (GUI): Файл → Сохранить как → тип «PNG (с настройками)» (НЕ «PNG-снимок» — он даёт низкое качество); размер A0 (1189×841 мм); Точок на дюйм = 600 dpi (максимум в списке); Глубина = 24-битовый RGB. Итог: PNG 28087×19866, кромки 1 px — эталон резкости (зум владельца идеален).
2. То же через J-Link API: pfcWindow.BitmapImageExportInstructions_Create(W,H) в ДЮЙМАХ: A0 = 46.811 × 33.110; SetDotsPerInch(RASTERDPI_600); SetImageDepth(RASTERDEPTH_24); путь .png; экспорт Window.ExportRasterImage. Модуль: CREO_FMT=bitmap, размеры аргументами W H.
3. ВАЖНО: API-экспорт пишет PNG почти без сжатия (A0 ≈ 1.67 ГБ, «не открывается»). Обязателен пересжим: PIL save(compress_level=9, optimize=True) → 3.0 МБ без потерь.
4. Кроп ДО уменьшения, на полном A0: маска фона (b−r) ≥ 40 и r < 40 и g < 130 (фон синий; бирюзовые вставки g≈200 НЕ режутся); bbox объекта + отступ 2%; вырезать. Прозрачность — ключинг от границ (связность), иначе светлые грани вырезаются насквозь.
5. Уменьшение до 868 px (холст 940): LANCZOS по ПРЕМУЛЬТИПЛИЦИРОВАННОЙ альфе, БЕЗ шарпинга. Любой sharpen (UnsharpMask) даёт лесенки на линиях — визуально хуже (слово владельца 23.12.2026: чистый вариант без USM лучший). Альфа — только премультипликация.
6. Ограничение: Window.Activate() в J-Link → XToolkitBadContext, ProCmdViewRefit не применяется, поэтому в A0-кадре модель занимает ~1/3 — кроп это компенсирует (объект всё равно ~9500–13000 px). Для «деталь на весь кадр» нужен GUI-экспорт владельца или отдельный фикс активации окна.
7. Форматы: PNG-24 (без потерь, ~140 КБ на 940) — рекомендуется; WebP lossless (~85 КБ); PNG-8 256 цветов — НЕ использовать (полосатость на гранях, max diff 30).
8. Файлы в папке модели: old-jpeg1/2.png (старые, НЕ удалять никогда), <кат>-a0-source.png, <кат>-a0-crop.png (+ финальные 940 <кат>-jpeg1/2.png).
- 🔴 **Батл 23.12.2026 (12 раундов, DeepSeek):** приняты bbox по наибольшей связной компоненте, маска фона по градиенту БЕЗ связности (полости!), цвет модели не трогать, поворот X55/Y35 вместо X90, LANCZOS без шарпа, поля ≥36. Визуальные оценки «поле 0%»/«обрезка» по превью дважды ОПРОВЕРГНУТЫ пиксельным замером → обязателен авточек (qa_check: поля ≥32, фон ≤0.05%, центровка ±4).
- 🔴 **clip_always=no (23.12.2026):** внедрён в конфиг рендера, но на ChM-разнесёнках кадр/bbox не изменились → «клип» советника НЕ подтверждён; проверять отдельным рендером детали/ортопроекцией. Также: SetZoom ведёт себя нелинейно (0.9 → объект 154×80 px) — зумом клип не лечить. Стандарт кадра: 868/36, без USM; QA поля ≥32, фон ≤0.05%, |cx|,|cy| ≤12.
- 🔴 **Разнесёнка: поворот X25 по умолчанию (23.12.2026).** «Срезанные» кольца/крепёж — не клип, а перекрытие деталями при Explode: поворот вида X25 (CREO_EXPLODE_ROT, default 25) раскрывает их. clip_always=no на кадр не влияет; SetZoom линейный (0.95 → bbox −10%), клип им не лечится.

### ИТОГ НАПРАВЛЕНИЯ «РЕНДЕРЫ Creo» (23.12.2026, финал)
**Пайплайн (единственный штатный):**
1. Creo 13, GUI-сессия ВИДИМАЯ (-i:rpc_input), J-Link. Экспорт PNG «с настройками»: BitmapImageExportInstructions_Create(W_in,H_in); A2 = 23.3858×16.5354 дюйма (для пакета), 600 dpi (RASTERDPI_600), 24-bit (RASTERDEPTH_24). API пишет PNG почти без сжатия — обязательна пересжимка PIL (compress_level=9) при сохранении источника.
2. Конфиг сессии: datum_display=no, clip_always=no (на кадр не влияет, но безвредно).
3. Разнесёнка: Explode() (сохранённые R1/«По Умолчанию» у части узлов zero_deltas), затем поворот вида **X25** (CREO_EXPLODE_ROT, default 25) и обязательный **undo-поворот** после экспорта (иначе накапливается в сессии).
4. Пост: маска фона по градиенту строк (допуск 18) БЕЗ ограничения связностью (вырезает фон в полостях); объект = НЕ фон; bbox по наибольшей связной компоненте; кроп на полном разрешении; уменьшение LANCZOS по премультиплицированной альфе до 868, холст 940, поля 36; БЕЗ шарпа (USM даёт лесенки).
5. Цвет модели не трогать: бирюза, магента-маркеры, жёлтый/оранжевый/фиолетовый, красные вкладыши — штатные цвета.
6. Детали без сохранённого вида: поворот X52 (для VGM_1383_00_03 — X35: X52 даёт торец 7041×472).

**Приёмка (qa_check, автоматически в пакете):** поля ≥32 px; остаток фона ≤0.05% И связная компонента <20 px; |cx|,|cy| ≤12 px. Порог 36 px — штатный.
**Ограничения:** портретные bbox дают боковые поля 15–35% (следствие пропорций, не дефект); метрики «потерянных рёбер» нет; у части моделей Explode-раскладка нестабильна между сессиями (001: bbox 1391–2222) — нужен фиксированный exploded-state; модели DGK-401-001/003, D-401-002, PPl-401-003 не найдены в search path Creo.
**Артефакты:** кадры — <каталог>-jpeg1/2.png (940 RGBA) рядом с old-jpeg1/2.png (не удалять); отчёты — D:\AI\tmp\battle\render_edges\REPORT_battle2/3_kilo_2026-12-23.md.
- ⚠️ **Пакет vs X25 (23.12.2026):** в пакетном режиме поворот разнесёнки нестабилен (накопление CurrentViewRotate; undo даёт пустые экспорты) — пакет рендерится с поворотом 0; X25 (CREO_EXPLODE_ROT=25) применять вручную/GUI. Авто-вписывание по пробе отключено (CREO_AUTOFIT=none).

### API-ГАБАРИТЫ И ОРИЕНТАЦИЯ (23.12.2026, проверено на живых моделях)
- **bbox есть**: Solid.GetGeomOutline() → Outline3D из 2 точек (min/max) в единицах модели; Solid.EvalOutline(Transform3D, ModelItemTypes) — то же с трансформом/исключениями. Отдельного bbox-метода нет (SimpRepBoundBox — пустой интерфейс).
- **центр/масса**: Solid.GetMassProperty("") → Volume, Mass, GetGravityCenter() (Point3D: get(0..2)), инерция и главные оси (=√(I/m)).
- **матрица вида**: ViewOwner.GetCurrentViewTransform() → Transform3D; 8 углов bbox через TransformPoint → Eu,Ev,cu,cv,wmin,wmax. Центр проекции = пересечение диагоналей.
- **верх/низ**: из матрицы вида определяем, какая ось модели смотрит вверх кадра; авто-классификация orient class=compact|axial|plate и флаги END_ON_LONG, PLATE_EDGE_ON, AXIAL_NOT_VERTICAL, VIEWUP_MISMATCH, VIEWUP_UNVERIFIED.
- **формулы фита**: k* = F·S/max(Eu,Ev), F=0.85; pan Δ = (S/2 − c_px)/g; инвариант «все 8 углов в [0,S]»: max|u−cu| ≤ S/(2k*), max|v−cv| ≤ S/(2k*).
- **ФАКТЫ-ОГРАНИЧЕНИЯ (важно)**: ScreenTransform pan/zoom в A2-экспорт применяются нелинейно/частично (pan X ≈4510 px/ед., pan Y почти не влияет; zoom меняет P в пределах 5%); команды ProCmdViewFit/ViewAll/ZoomFit/ZoomToFit/Refit выполняются, но **не центрируют** (смещение ~4.5 тыс. px) и состояние вида накапливается между прогонами; SetCurrentViewTransform меняет вид целиком (ориентацию/масштаб), не только target — кадр «портрет» вместо «фасада».
- **Практический вывод**: для детерминированного кадра сохранять **именованный вид (WEB)** в GUI Creo по каталогу и экспортировать его; headless-подгонку pan/zoom не использовать.
- **Приёмка**: сравнивать с одноимённым old-jpeg*.png (object ±5%, поля ±10 px, gold ±0.3 п.п.); эталон ChM-401-001: object 886×828, поля 30/82/27/27, fill 30.9%, gold 2.18%.

## РЕГЛАМЕНТ ПАЙПЛАЙНА РЕНДЕРА (слово владельца 24.12.2026 — ОБЯЗАТЕЛЬНО)

**Строгий порядок, ничего лишнего:**
1. Открыть сборку (J-Link `RetrieveModel`, `ChangeDirectory` в папку модели; кириллица — через env `CREO_MODEL_DIR`, не в аргументах консоли).
2. Закрасить с выделением кромок: `SetConfigOption("display","shadewithedges")` + скрыть датумы/аннотации (`display_annotations/planes/axes/points/datum_display=no`) + `Display()`.
3. Ориентация — сохранённый вид сборки (в GUI) или текущая камера.
4. «Вписать» — mapkey `zz` → `~ Command \`ProCmdViewRefit\`;` в `config.pro` при старте Creo + UI-ввод (SendKeys/Robot) в активное окно. `RunMacro` из J-Link вид НЕ меняет (`XToolkitBadContext`).
5. Вывод PNG: **A2, 24-бит RGB, 600 dpi** — `BitmapImageExportInstructions_Create(23.3858, 16.5354)` (дюймы), `SetDotsPerInch(RASTERDPI_600)`, `SetImageDepth(RASTERDEPTH_24)`, путь `.png`; затем пересжимка PIL (`compress_level=9`) и кроп/центрирование в 940×940.
   - **ПОРЯДОК ОБЯЗАТЕЛЕН (слово владельца 24.12.2026):** удаление фона и кроп bbox — в МАКСИМАЛЬНОМ разрешении (A2 600 dpi), и ТОЛЬКО ПОТОМ даунскейл LANCZOS в 940×940. При высоком разрешении линии и грани дают чёткие пиксели; кроп в макс. разрешении гораздо лучше, чем ресайз до кропа.

**ЖЁСТКИЕ ЗАПРЕТЫ (иначе брак/блокировка):**
- Код НЕ двигает модель/сборку по окну: никаких `SetPanX/SetPanY/SetZoom/SetScreenTransform`, autofit/exactFit/fitZoom, `SetCurrentViewTransform` — по умолчанию выключены (только явные env `CREO_SETVIEW/CREO_EXFIT/CREO_FITZOOM=on`).
- Окно Creo НЕ поднимать поверх всех: `HWND_TOPMOST`/агрессивный `SetForegroundWindow` запрещены (окно не закрыть без перезагрузки). Максимум — `ShowWindow(SW_MAXIMIZE)`.
- Подключение J-Link: `Connect(null,null,"PID=<pid>",60)`; без PID — `XToolkitNotFound`.

**Тест-порядок:** сначала 1 модель — 1 рендер — стоп, проверка владельцем; только потом пакет.

### ВЫБРАННЫЙ СПОСОБ КРОМОК — ВАРИАНТ 6 (слово владельца 24.12.2026)
- Экспорт **квадратом 23.5×23.5 дюйма** (14100×14100 px @600 dpi) — ровно 15× до 940 (идеальный суперсэмплинг).
- Ресайз **BOX/AREA** (`RENDER_FILTER=box`, дефолт) — без LANCZOS-ringing.
- Перекраска рёбер **утолщённая**: `RENDER_EDGE_R=3`, `RENDER_EDGE_D=22` (дефолты) — кромки переживают 15× даунскейл.
- Preblur и USM НЕ применять (preblur размывает, USM даёт ореолы — отклонены владельцем).
- Порядок неизменен: фон/кроп в макс. разрешении → затем BOX-даунскейл в 940×940.

### РАБОЧАЯ ПАПКА И ТАЙМИНГИ (слово владельца 24.12.2026)
- **Рабочий код — на Z:** `Z:\PTC\Каталоги (сборки, деталировка...)\000_АВТОМАТИЗАЦИЯ\creo_render` (НЕ песочница `D:\AI\tmp\render_probe`). Там: CreoRender.java, render_post.py, org_render.ps1, batch_render.ps1, OpenAny.java, bat-файлы, creo_cfg\config.pro (с mapkey zz), map.txt, models.txt, pfcasync.jar.
- **Выход карточек:** `D:\AI\tmp\РЕНДЕРЫ\<каталог>\<карточка>\<карточка>-jpeg1/2.png`; `old-jpeg1/2.png` не трогать.
- **Тайминги (запас, чтобы не обрезалось):**
  - ориентация (после Display/refit) — **~6 с** (`Thread.sleep(6000)`, CreoRender.java:233);
  - разнос (settle после Explode) — **~4 с** (2500 + 1500 мс, :358);
  - вписывание (RunMacro 500 мс + robotRefit 1890 + пауза 2200 + robotRefit 1890) — **~6,5 с** (:365–366);
  - затем экспорт PNG (без паузы).
- **Проверка обрезки:** `compare_all.py` считает bbox/margins old↔new; `CUT=True` при min margin < 8 px — так ловится «обрезалось по первую деталь».

### РАЗНЕСЁНКА (jpeg2) — слово владельца 24.12.2026
- Порядок строго: открыть сборку → закрасить с кромками → ориентация → **разнести (`Assembly.Explode()`)** → **вписать (mapkey `zz`)** → вывод PNG (A2 600 dpi 24-bit → фон/кроп в макс. разрешении → 940×940).
- Поворот вида (`CurrentViewRotate`, X25 и т.п.) НЕ применять — только «разнести → вписать».
- `Explode()` может вернуть `XToolkitNoChange`, если сборка уже разнесена в сессии — это норма, состояние уже разнесённое.
- `UnExplode()` перед собранным кадром (jpeg1) — чтобы кадр был в собранном состоянии.
- Карточки кладутся в `D:\AI\tmp\РЕНДЕРЫ\<каталог>\<модель>\<каталог>-jpeg1/2.png`; `old-jpeg1/2.png` НЕ удалять и не перезаписывать.
