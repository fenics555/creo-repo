# SKILL_creo_jlink_direct (reference)

> Нарезка F-3 (проход 5, 27.12.2026): main [SKILL_creo_jlink_direct.md](../SKILL_creo_jlink_direct.md) — оглавление и якоря; сюда перенесено дословно: вводная, «Когда JLINK, а когда CREOSON»–«ПОДКЛЮЧЕНИЕ / ЗАПУСК / ЗАВЕРШЕНИЕ».

Когда нужна **своя программа** (Java-утилита, обработчик, плагин), а не JSON-рутина:
JLINK даёт полный доступ к `pfc*` и не требует сервера.

## Когда JLINK, а когда CREOSON
| Задача | Средство |
|---|---|
| Рутина: открыть/переименовать/скопировать/параметр/BOM/картинка | **CREOSON** (JSON, дёшево) — `SKILL_creo_creoson_routine.md` |
| Своя программа, цикл по сотням моделей, тонкая логика, экспорт пачкой, UI-команды | **JLINK** (этот скилл) |
| Уже есть сервер Давыдовки | Creo.JS (канал Creo.JS + Python-сервер 8000) |

Один слой `pfc*` — много каналов (Creo.JS, Object TOOLKIT C++/Java, VB API, Web.Link, JLINK);
**CREOSON = JSON поверх JLINK**.

## СРЕДА (без этого `UnsatisfiedLinkError: Can't find dependent libraries`)
```java
System.loadLibrary("pfcasyncmt");           // или pfcasync
```
- **КАТОРАГИЧЕСКИ НЕ ЗАШИВЫВАЙ ПУТЬ** вида `D:\PTC\CREO12\Creo 12.4.2.0\Common Files` (02.10.2026):
  версия меняется (дом уже на **CREO13**, дальше будет CREO14), и зашитый путь ломает инструмент молча.
  Бери путь из **источника истины**, порядок такой:
  1) боевой бат запуска `Z:\PTC\CREO-START\START-STD\CREO-START.bat` → строка `set CREO_EXE=…`
     (из неё: `...\Creo <верс>\Parametric\bin\parametric.exe` → `...\Creo <верс>\Common Files`);
  2) настройки дома (`data\<инструмент>_settings.json`, ключ `creo_common`);
  3) автопоиск `D:\PTC\CREO*\Creo *\Common Files`, где есть `x86e_win64\lib` (признак рабочей).
  Готовый искатель в доме: `agent\creo_comb\creo_find.py` (печатает путь в stdout, проверка `-v`).
  Ниже все примеры показывают CREO12 для наглядности — **подставляй найденный путь**.
- JVM-флаг `-Djava.library.path="<те же две папки>"`;
- `PRO_COMM_MSG_EXE` = `...\x86e_win64\obj\pro_comm_msg.exe`;
- classpath: `pfcasync.jar` (`Common Files\text\java`) + `pfcasyncmt`.
   ⚠️ Пробелы в пути ломают classpath при `Start-Process` → держать `pfcasync.jar` рядом с классом, `-cp ".;pfcasync.jar"`.
   - **Версия jar (22.12.2026, `javap`):** копия в `D:\AI\tools\agent\creo_export\pfcasync.jar` = **CREO12** (1 205 062 Б), боевая — **CREO13** `...\Common Files\text\java\pfcasync.jar` (1 207 728 Б). `RasterType`/`DotsPerInch`/`RasterDepth` на обеих **одинаковы** (PNG нет, DPI ≤ 600). Ограничения рендера — `Creo\API\SKILL_creo_jlink_raster_render.md`.

## ПОДКЛЮЧЕНИЕ / ЗАПУСК / ЗАВЕРШЕНИЕ
```java
pfcAsyncConnection.Connection c =
    pfcAsyncConnection.AsyncConnection_Connect(null, null, null, 60);   // к ЗАПУЩЕННОМУ Creo
// либо запустить Creo:
// c = AsyncConnection_Start("pro -g:no_graphics -i:rpc_input", null);
Session s = c.GetSession();
s.GetCurrentDirectory();
// ... работа ...
c.Disconnect(5);   // Creo ОСТАЁТСЯ живым
// c.End();        // закрыть Creo
```
Проверено живьём (22.09.2026): Creo остаётся работать после `Disconnect`.

Факты 18.12.2026 (`pfcasync.jar`, `javap` + живой прогон):
- `AsyncConnection_Connect(program, startupOptions, connectionOptions, timeout)` —
  `connectionOptions` НЕ адресует по `PID=<pid>`: при двух живых Creo `Connect` даёт
  `XToolkitAmbiguous` всё равно (проба `state_probe.py`, `PID=916`).
- Native `Connect` НЕ цепляется к обычному GUI-инстансу Creo: нужен активный J-Link-сервер
  (`-i:rpc_input` при старте, или Tools → J-Link → Startup в UI) — иначе `XToolkitNotFound`
  (живая проба 18.12.2026). Один инстанс + J-Link активен →Connect проходит; при двух —Ambiguous (134).
- `AsyncConnection_Start` на этой машине: инстанс поднимается (2 прогона, pid 3396 и 17364),
  но прогон висял 10–15 мин без `.wrl` ( likely лиценсия занята GUI-инстансом — 1 лицензия).
  Закрыт адресно по pid. Итог 18.12.2026: живой путь = ОДИН инстанс + J-Link активен.

