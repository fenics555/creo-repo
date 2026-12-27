# SKILL_creo_jlink_raster_render (reference)

> Нарезка F-3 (проход 6, 27.12.2026): main [SKILL_creo_jlink_raster_render.md](../SKILL_creo_jlink_raster_render.md) — оглавление и якоря; сюда перенесено дословно (фактически: §9–§12, ЖИВЫЕ ФАКТЫ 23.12.2026, ЭТАП 1, §8).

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
