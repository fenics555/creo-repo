# SKILL_creo_jlink_raster_render (reference)

> Нарезка F-3 (проход 6, 27.12.2026): main [SKILL_creo_jlink_raster_render.md](../SKILL_creo_jlink_raster_render.md) — оглавление и якоря; сюда перенесено дословно (фактически: §3–§7).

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
