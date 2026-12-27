# SKILL_creo_jlink_direct (reference)

> Нарезка F-3 (проход 5, 27.12.2026): main [SKILL_creo_jlink_direct.md](../SKILL_creo_jlink_direct.md) — оглавление и якоря; сюда перенесено дословно: «CREOSON ИЛИ БЕЗ НЕГО»–«КОНВЕЙЕР S3D4 БЕЗ CREOSON».
## CREOSON ИЛИ БЕЗ НЕГО
Рутина PDF **не требует CREOSON**: скан делает Java (обход папки), экспорт — JLINK-ом.
CREOSON остаётся нужен инструментам агента (`creo_status`, `creo_session`, `parameter:*`, `bom:*` …),
но он — JVM-мост и падал живьём (23.09.2026 порт 8080 отвалился и поднимался заново).
Правило: **рутина дома (PDF) — прямой JLINK; CREOSON — для интерактивных инструментов агента**.

## ГРАБЛИ
1. `ParamValue` — не строка: печатать через типовой геттер (`GetStringValue`/`GetDoubleValue`).
2. Пробелы в пути к `pfcasync.jar` ломают classpath; пробелы в `-Djava.library.path` (`Creo 12.4.2.0`)
   при `Start-Process` рвут аргумент → `Could not find or load main class 12.4.2.0\Common`. Запуск — `.bat`.
3. Русские имена параметров/путей: данные корректны, но консоль (cp866) рисует `???` — писать в файл UTF-8.
4. Java 25: WARNING про native access — не ошибка.
5. Одновременно с CREOSON: если Creo один — работать можно, но не смешивать длинные операции в одной сессии.
6. Ошибки JLINK — исключения `pfcExceptions.*` (напр. `pfcDrawingCreateError`, `XToolkitGeneralError`),
   ловить по каждой операции и логировать (одна упавшая не должна убивать всю программу).
7. **DXF/DWG и все 2D-форматы на детали** дают `XToolkitGeneralError` — нужен ЧЕРТЁЖ (2D-модель).
   **PDF на детали отказывает** (`XToolkitInvalidType`) — PDF/DXF/DWG/2D только для ЧЕРТЕЖА.
   Проверенно-рабочие на детали: **STEP3D, IGES3DNew, VRML, NEUTRAL**.
   ⚠️ **Creo добавляет суффикс версии** к имени файла: просили `pin_splitk.neu` — получили `pin_splitk.neu.1`
   (повтор — `.neu.2`). Проверку наличия результата делать по префиксу, иначе ложный «FAIL».
8. `model.Export(путь, инструкции)` — имя файла для VRML игнорируется (передавать `""`).
9. Долгий вызов с обрывом соединения подвешивает мост PTC — лечится только сбросом Creo+CREOSON по PID.
10. `pfcBaseSession.CreateFeature` (и ряд других) — «not implemented in the current release»: читать описание
    перед использованием, а не верить названию.

## ГОТОВЫЙ ИНСТРУМЕНТ ДОМА
`D:\AI\tools\agent\creo_export\` — программа экспорта (не выбрасывать, расширять):
`CreoExport.java` + `creo_export.bat` (env + автокомпиляция + java) + `_test_all.bat` + `pfcasync.jar` + README.
`creo_export.bat step|iges|vrml|pdf|neutral|dxf3d|stl <модель> [папка]`, код возврата 0/1.
Живая приёмка 23.09.2026: `OK pin_splitk.stp 13467 bytes`, `EXPORT OK`.

## ФАЙЛЫ
**Разбор исследования целиком:** `D:\AI\repo\Creo\README_jlink_direct.md` (README: пробы, среда, API, экспорт, грабли).
Конспект: `D:\AI\PROBA\jlink_direct_probe_notes.md`. Пробы: `D:\AI\PROBA\jlink_probe\{DirectProbe,DirectProbe2,DirectProbe3}.java`. *(исторический пример, файла может не быть)*
Карты API: `pfc_api_full_map.txt`, `pfc_api_key_methods.txt`, `pfc_methods_by_class.txt` (скрипт `parse_otk_v2.py`).
Инструмент: `D:\AI\tools\agent\creo_export\` (+ его `README.md`).
Соответствие CREOSON↔`pfc*`: `Creo\CREOSON\SKILL_creo_creoson_pfc_map.md`. Конспект полигона: `D:\AI\PROBA\POLYGON_NOTES.md` §17, §19, §20. *(исторический пример, файла может не быть)*

## СЕССИЯ И ИМЕНА МОДЕЛЕЙ — ЖИВЫЕ ОШИБКИ 22.12.2026 (VRML для PLM/сайта)
- **`pfcExceptions$XToolkitNotFound`** — J-Link не нашёл живую сессию Creo. Причины: Creo не поднят,
  поднят не полностью (нет `pro_comm_msg`) или стартовал в no_graphics без toolkit-канала.
  Лечение: проверить процессы (`nmsd`, `pro_comm_msg`), при необходимости скрытый перезапуск —
  правила старта в `Creo\INFRA\SKILL_creo_creostart_fleet.md` §«Запуск Creo для агента — скрыто».
- **`pfcExceptions$XUnknownModelExtension`** — в Creo передано имя с суффиксом версии (`.asm.1`, `.prt.1`).
  Для `creo_export.bat`/J-Link имя модели — **без версии** (`23-1017gri.asm`, `23-1017gri-01-dor.prt`);
  `mesh_builder.build_via_creo` делает это сам (`re.sub(r"\.\d+$", "", stem)`), ручные прогоны — тоже.
- **Тихая деградация:** `mesh_builder.build(path, precise=True)` при любом сбое J-Link возвращает `None`
  (без исключения). Диагностировать только ручным `creo_export.bat vrml <модель> <папка>` — он печатает
  причину (`ERR: com.ptc.pfc...`). Время `build` < 1 с — верный признак раннего выхода батника.
- Живой факт: деталь `23-1017gri-01-dor.prt` (398 КБ) при живой сессии экспортируется за секунды;
  сборка требует, чтобы все компоненты были доступны Creo (копия одного `.asm` в temp без деталей — нет).

## КОНВЕЙЕР S3D4 БЕЗ CREOSON (слово владельца 22.12.2026: CREOSON не использовать)
- **Запрет:** CREOSON (`view:list_exploded`, `view:activate`) — НЕ применять. Только чистый J-Link (`pfcasync.jar`).
- Механизм (проверен на 23-1017GRI и P-527-TG-1F): `creo_export.bat inst <asm> <out>` → дамп `#STATES/#STATE/#INST/TF1`
  (TF1 = ComponentPath.GetTransform(true) по состояниям); `creo_export.bat vrml <asm> <dir> <state>` по каждому
  состоянию (`""`=base/UnExplode, затем `JPEG`, `KATALOG`, `RAZN`) → в подпапке лежит главный `<asm>_asm.wrl`
  с `Inline` на `<part>_prt.wrl`; `mesh_builder.build_from_live(<dir>/base, dump)` → `{mesh, instances, states, face_inst}`;
  `mesh_codec.encode(...)` → **S3D4**.
- Живые числа: 23-1017GRI — inst 20, JPEG 12 / KATALOG 7, 13 162 грани, 123 896 Б; P-527-TG-1F — inst 24,
  JPEG 13 / KATALOG 8 / RAZN 17, 17 674 грани, 157 119 Б (эталон завода — 125 143 Б).
- Грабля: Creo пишет `.wrl`-файлы в OEM-кодировке, а `Inline url` — в UTF-8; перед `build_from_live` нормализовать
  ссылки (не-ASCII → `.` в маске, сопоставить с фактическими именами), иначе `FileNotFoundError` на кириллице.
- **Зависания пакета:** на части сборок `vrml`-экспорт состояния виснет без вывода (Creo-диалог/багаж сессии);
  обход — таймаут 240 с на вызов + перезапуск Creo каждые 15 сборок + `EraseUndisplayedModels` каждые 5 (живой прогон 22.12.2026).
- **`zero_deltas`:** состояния есть, но entries пусты — это «ориентационные» состояния (KATALOG/JPEG без разнесения);
  для ползунка нужен `RAZN`/`Разнесение По Умолчанию`; аудит 22.12.2026: 87 ok_states против 17 zero_deltas (DGK/KPG/DF/ChM).
- **RAM пакетного прогона:** каждая сборка остаётся в сессии Creo — пакет забивает память; вызывать
  `Session.EraseUndisplayedModels()` каждые ~10 моделей отдельным J-Link-вызовом (проверено: `ERASE OK`), иначе сессия пухнет.
  `Session.EraseUndisplayedModels()` каждые ~10 моделей отдельным J-Link-вызовом (проверено: `ERASE OK`), иначе сессия пухнет.
- Состояние `Разнесение По Умолчанию` (кириллица в имени) через cmd не передаётся — перечислять состояния через
  `vrml ... "*"` (звёздочка через cmd/`%*` РАСШИРЯЕТСЯ — вызывать только через Python `subprocess` без shell)
  либо брать ASCII-имена `JPEG/KATALOG/RAZN`.
