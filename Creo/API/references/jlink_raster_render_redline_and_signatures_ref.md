# SKILL_creo_jlink_raster_render (reference)

> Нарезка F-3 (проход 6, 27.12.2026): main [SKILL_creo_jlink_raster_render.md](../SKILL_creo_jlink_raster_render.md) — оглавление и якоря; сюда перенесено дословно (фактически: вводная + §1–§2).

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
