# SKILL_creo_jlink_direct (reference)

> Нарезка F-3 (проход 5, 27.12.2026): main [SKILL_creo_jlink_direct.md](../SKILL_creo_jlink_direct.md) — оглавление и якоря; сюда перенесено дословно: «pfcAssembly: состояния разнесения»–«КАК САМОМУ РАЗВЕДАТЬ ЛЮБОЙ МЕТОД» (+ ### Рабочий рецепт экспорта, ### Варианты `_Create`).
## pfcAssembly: состояния разнесения (ExplodedState) — факты 18.12.2026 (`javap`)
Инстансный интерфейс — `com.ptc.pfc.pfcAssembly.Assembly` (extends `pfcSolid.Solid`):
`GetIsExploded()`, `Explode()`, `UnExplode()`, `GetDefaultExplodedState()`,
`GetActiveExplodedState()`, `SetDynamicPositioning(boolean)`.
- `com.ptc.pfc.pfcAssembly.ExplodedState` extends `ModelItem`: только `Activate()`;
  имя — `ModelItem.GetName()`.
- Поиск состояния по имени: `ModelItemOwner.GetItemByName(ModelItemType.ITEM_EXPLODED_STATE, name)`
  (константа `ITEM_EXPLODED_STATE` в `com.ptc.pfc.pfcModelItem.ModelItemType`).
- В `pfcasync.jar` НЕТ `GetExplodeState(name)` / `SetExplodeState` / `SetExplodeMode` —
  проверено `javap`, не выдумывать. CREOSON `view:activate` display-состояния НЕ активирует
   (факт 18.12.2026, `explode_collect.py`).
   Хелп-факты 18.12.2026: `otk_java_doc\online_help\creo_toolkit\user_guide\Exploded_Assemblies.html` подтверждает Java `pfcAssembly.Assembly.GetIsExploded`, `Explode`, `UnExplode`, `GetActiveExplodedState`, `GetDefaultExplodedState`, `pfcAssembly.ExplodedState.Activate`; `Setting_Up_a_Noninteractive_Session.html` подтверждает `AsyncConnection_Start("pro -g:no_graphics -i:rpc_input", text_dir)`, both required; `ProJlinkApplicationStart` — внутренний Pro Toolkit запуск J-Link внутри Creo, не адресация внешнего async-подключения.
- Факты live-прогона 18.12.2026 (Этап 1, Connect к единственному живому инстансу, rc=0):
  state names ФАКТ по API: `JPEG`, `KATALOG`, `Разнесение По Умолчанию`; base instances=2,
  verts 1790, faces 3606, face_inst match=True; entries: JPEG=2, KATALOG=2, default=0.
  .s3d записан без mesh_blobs (`write_db=False`, декод подтверждён).
- Грабля: путь модели с суффиксом версии (`…asm.1`) → `XUnknownModelExtension`
  (`CreoExport.java:49`: ext берётся после последней точки). Подавать имя без версии
  (`23-1017gri.asm`) — Creo сам резолвит последнюю версию из рабочей папки.
- Грабля: `File.mkdirs()` возвращает false на существующей папке (`CreoExport.java:145`)
  → `ERR subfolder` при повторном прогоне; чистить подпапки OUT перед прогоном.
- Грабля: `parse_wrl` читает Inline url с диска (`mesh_builder.py:279–285`) — гасить `.wrl`
  строго ПОСЛЕ parse, не внутри читателя текстов.
- Рабочий рецепт для VRML-экспорта по состоянию (`CreoExport.java`):
  `Assembly asm = (Assembly) m;` → `GetItemByName(ITEM_EXPLODED_STATE, name)` →
  `st.Activate()` → если `!asm.GetIsExploded()` → `asm.Explode()` → `Export` (VRML) —
  дельты трансформов видны в `Transform` перед `Inline` (сравни с базовым прогоном).

## РЕЦЕПТЫ
```java
// модель
ModelDescriptor d = pfcModel.ModelDescriptor_Create(ModelType.MDL_PART, "pin_splitk", null);
Model m = s.RetrieveModel(d);

// параметры
Parameters ps = ((ParameterOwner) m).ListParams();
for (int i = 0; i < ps.getarraysize(); i++) {
    Parameter p = ps.getitem(i);
    String name = p.GetName();          // может быть РУССКИМ
    // p.GetValue() → объект ParamValue: нужен типовой геттер (GetStringValue/GetDoubleValue…),
    // иначе печатается как com.ptc.pfc.Implementation.pfcModelItem$ParamValue@hash
}

// масса/объём/площадь
MassProperty mp = ((Solid) m).GetMassProperty(null);
mp.GetMass(); mp.GetVolume(); mp.GetSurfaceArea();

// файловые операции pfcModel: Backup / Save / Rename / Copy / CopyAndRetrieve / Erase / Display
// зависимости: m.ListDependencies(); m.ListDeclaredModels();
```
Живой результат: 47 параметров + `mass=0.002014…` с `pin_splitk.prt` (проба 2).

## КАРТА API: 717 классов (`otk_methods.txt`, 4159 строк)
Крупные: `pfcBaseSession` 87 · `pfcMaterial` 72 · `pfcModel` 41 · `pfcSolid` 40 · `pfcDisplay` 28 ·
`pfcFamilyMember` 25 · `pfcTable` 25 · `pfcSession` 24 · `pfcFeature` 21 · `pfcSelection` 21 ·
`pfcMassProperty` 21 · `pfcView2D` 20 · `pfcModel2D` 19 · `pfcWindow` 19 · `pfcServer` 19 ·
`pfcDimension2D` 18 · `pfcSheetOwner` 17 · `pfcAssembly` 13.
Полные карты: `D:\AI\PROBA\pfc_api_full_map.txt`, `pfc_api_key_methods.txt` (скрипт `parse_otk_v2.py`). *(исторический пример, файла может не быть)*

## ЭКСПОРТ/ИМПОРТ: 69 классов `*Export*`
Формат = свой класс `pfc*ExportInstructions`, передаётся в `Model.Export(...)`:
STEP 3D/2D/File, IGES 3D/New/File, DXF 2D/3D, DWG 2D/3D, PDF(8), STL ASCII/Binary, VRML(+Direct/Model),
JT 3D, Parasolid 3D, ACIS 3D, NEUTRAL, CGM(6), VDA, SET, FIAT, Medusa, Inventor, CATIA (Product/Part/CGR/
Facets/Model/Session), SolidWorks (Asm/Part), UG, CADDS, ProductView, Shrinkwrap(+Model 18), Render,
Raster(10)/Bitmap/JPEG/TIFF/EPS, BOM, FeatInfo, FeatId, Program, Material, Relation,
MFG CL / MFGFeat CL / MFGOper CL, `pfcCoordSysExportInstructions`(15), `pfcExport3DInstructions`(13).
Импорт: `pfcDWGImport2DInstructions`, `pfcSTEPImport2DInstructions`, `pfcIGES*Import*`,
`pfcConfigImportInstructions`, `pfcCableParamsImportInstructions`, `pfcConnectorParamsImportInstructions`,
`pfcSpoolImportInstructions`, `pfcProgramImportInstructions`, `pfcWireListImportInstructions`,
`pfcRelationImportInstructions`.

### Рабочий рецепт экспорта — ПРОВЕРЕНО ЖИВЬЁМ (22.09.2026)
```java
GeometryFlags f = pfcExport.GeometryFlags_Create();
f.SetAsSolids(true);

STEP3DExportInstructions step = pfcExport.STEP3DExportInstructions_Create(
        AssemblyConfiguration.EXPORT_ASM_SINGLE_FILE, f);
model.Export("D:\\out\\pin_splitk.stp", step);        // STEP3D  ✓ 13 466 б

IGES3DNewExportInstructions ig = pfcExport.IGES3DNewExportInstructions_Create(
        AssemblyConfiguration.EXPORT_ASM_SINGLE_FILE, f);
model.Export("D:\\out\\pin_splitk.igs", ig);          // IGES3D  ✓ 55 268 б

VRMLModelExportInstructions v = pfcModel.VRMLModelExportInstructions_Create("D:\\out\\");
model.Export("", v);                                  // VRML    ✓ pin_splitk_prt.wrl 26 233 б

DXFExportInstructions dxf = pfcModel.DXFExportInstructions_Create();
model.Export("D:\\out\\pin_splitk.dxf", dxf);          // ✗ XToolkitGeneralError —
                                                      //   DXF/2D-форматы нужен ЧЕРТЁЖ, а не деталь
```
Вывод: **программка-экспортёр на Java работает** (Creo остаётся жив после `Disconnect`).
Проба: `D:\AI\PROBA\jlink_probe\DirectProbe3.java` (+ `.class`), результат — `out6.txt`, файлы в `out\`. *(исторический пример, файла может не быть)*

### Варианты `_Create` (точные сигнатуры из `javap`)
- 3D с конфигурацией сборки: `*_Create(AssemblyConfiguration, GeometryFlags)` — STEP3D, IGES3DNew, JT3D,
  ParaSolid3D, ACIS3D, UG3D, CATIA*, SW*, VDA3D.
- Без аргументов: `DXF3DExportInstructions_Create()`, `DWG3DExportInstructions_Create()`,
  `CADDSExportInstructions_Create()`, `NEUTRALFileExportInstructions_Create()`,
  `PDFExportInstructions_Create()`, `ProductViewExportInstructions_Create()`,
  `BOMExportInstructions_Create()`, `MaterialExportInstructions_Create()`,
  `DXFExportInstructions_Create()`, `STEP2DExportInstructions_Create()`, `DWGSetupExportInstructions_Create()`.
- С именем файла: `IGESFileExportInstructions_Create()`, `STLASCIIExportInstructions_Create(String)`,
  `STLBinaryExportInstructions_Create(String)`, `InventorExportInstructions_Create(String)`,
  `CATIAFacetsExportInstructions_Create(String)`, `RenderExportInstructions_Create(String)`.
- С флагами 2D-модели: `IGES3DExportInstructions_Create(GeomExportFlags)`, `STEPExportInstructions_Create(...)`.
- `VRMLDirectExportInstructions_Create(String, String)`, `VRMLModelExportInstructions_Create(String)`.
- `AssemblyConfiguration`: `EXPORT_ASM_SINGLE_FILE` | `EXPORT_ASM_MULTI_FILES` | `EXPORT_ASM_FLAT_FILE` |
  `EXPORT_ASM_ASSEMBLY_PARTS`.
- `GeometryFlags`: `SetAsSolids/SetAsSurfaces/SetAsWireframe/SetAsQuilts(boolean)`.
- Вызов всегда: **`model.Export(путь, инструкции)`** (для VRML путь игнорируется → `""`).

## ПРИМЕРЫ PTC (готовые образцы!)
`...\otk_java_free\otk_java_appls\jlinkexamples\`: `pfcDrawingExamples`(57 КБ), `pfcExamplesMenu`(56 КБ),
`pfcReadBasicFeatPropertiesExamples`(19 КБ), `pfcServerExamples`(19 КБ), `pfcComponentFeatExamples`(14 КБ),
`pfcModelCheckExamples`(14 КБ), `pfcPopupExamples`, `pfcCommandExamples`, `pfcRelationExamples`,
`pfcExternalDataExamples`, `pfcParameterExamples`, `pfcFamilyMemberExamples`, `pfcSelectionExamples`,
`pfcSessionExamples`, `pfcDimensionExamples`, `pfcModelExamples`, `pfcDisplay*Examples`,
`MakeVRMLOnEraseExample`, `pfcServerExamplesWF4`;
асинхронные — `..\jlinkasyncexamples\`; сервлет — `..\jlink_servlet\`; загрузчик — `..\jlink_loader\`.
(Полная таблица — в `Creo\CREOSON\SKILL_creo_creoson_pfc_map.md`.)

## КАК САМОМУ РАЗВЕДАТЬ ЛЮБОЙ МЕТОД (методология дома)
1. **Справочник**: `...\Common Files\otk_cpp_doc\otk_methods.txt` — 4165 строк, **717 классов**,
   столбцы `C++ Header | C++ Class | C++ Method | Java Package | Java Class | Java Method | Exposure | Description`.
   Разбор: `D:\AI\PROBA\parse_otk_v2.py` → `pfc_api_full_map.txt`, `pfc_api_key_methods.txt`. *(исторический пример, файла может не быть)*
2. **Файл НЕ полный**: у `pfcDrawing`/`pfcUnits` методов почти нет — чертёжное API в `pfcModel2D`(19),
   `pfcView2D`(20), `pfcSheetOwner`(17), `pfcDimension2D`(18), `pfcDrawingDimCreateInstructions`(14),
   `wfcDrawingViewDisplay`(13).
3. **Истина — в jar**: `pfcasync.jar` = 1873 класса `com/ptc/pfc`. Список: открыть jar как zip,
   фильтр `*.class`. Сигнатуры: `javap -classpath pfcasync.jar com.ptc.pfc.pfcExport.pfcExport`.
   ⚠️ **Статический держатель `_Create` — вложенный класс с тем же именем**: `com.ptc.pfc.pfcExport.pfcExport`,
   `com.ptc.pfc.pfcModel.pfcModel` (НЕ `com.ptc.pfc.pfcExport` — тот не найдётся!).
4. **Копировать приём из примеров PTC** (см. ниже) — там готовые вызовы, включая `model.Export(...)`.

