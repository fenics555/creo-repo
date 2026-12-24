---
name: creo_creostart_fleet
system: Creo
description: Use when: вопросы про старт машин КБ, CREO-START, логи, трейлы, сетевую диагностику, локальные и сетевые папки, развертывание creoson
when: CREO-START, флот, трейлы, netdiag, логи, creoson, лицензия, config.pro
priority: high
date: 13.11.2026
executor: Cline
---

# Архитектура флота КБ: что локально, что на сети и почему

## Главный принцип
Сеть Z: = общие настройки и точка сбора. Локаль D: = всё, что каждая машина
переписывает ежесекундно и что на сети конфликтует при одновременной перезаписи
одних и тех же файлов (правило пользователя от 15.09.2026, выведено из вылетов).

## Z:\PTC\CREO-START\START-STD — общая папка
- config.pro — главная настройка Creo всего КБ; локальные пути внутри неё
  (TEMP, trails, last_session) указывают на D:\PTC\CREO-LOCAL-SETUP каждой машины.
- CREO-START.bat (v15) и CREO-START.vbs (тихий старт) — общий запуск стека и Creo.
- STIRKA.BAT — чистка мусора на локальном D: и развертывание creoson с Z:.
- logs\ — журналы старта: start_log.txt, ollama.log, creoson.log, agent_console.log;
  ротация: больше 2000 строк -> оставить последние 1000.
- fleet\<МАШИНА>.json — две цифры: СОЕДИНЕНИЕ (линк адаптера, Мбит/с) и ДОСТУП
  (реальное чтение 10 МБ с шары, Мбит/с).
- netdiag\<МАШИНА>.log — диагностика netdiag.ps1: адаптеры, net use Z:, пинг сервера,
  скорость записи/чтения 1 и 100 МБ; вызывается из хвоста CREO-START.
- fleet_trails\<МАШИНА>__trail.txt.N — трейлы прошлых сессий всех машин, ротация
  последние 20; агент читает эту папку для «кто и когда работал в Creo».
- agent_url.txt — переопределение адреса витрины (по умолчанию 192.168.88.159:8765).

## D:\PTC\CREO-LOCAL-SETUP — локальная папка машины
- TEMP\ и TEMP\trails\ — sim_run_tmp_dir, trail_dir, last_session_directory_path
  из config.pro; локальны, потому что трейлы и sim-файлы пишутся непрерывно.
- creoson\ — локальный сервер CREOSON (JLINK привязан только к локальному Creo),
  порт 8080 localhost; развертывает STIRKA.BAT робoкопией с
  Z:\PTC\CREO-LOCAL-SETUP\creoson, поднимает CREO-START по наличию creoson_run.bat.
- CREO-LOCAL-START\ — аварийный кэш: робoкопия START-STD кроме config.pro, локальный
  config.pro без строк Z: (findstr /V), Creo_LOCAL.bat для старта Creo без сети.
- License\ — лицензия Creo, только локально, ставится администратором вручную;
  скрипты дома в эту папку не входят.
- ДЕРЕВО-ПОСТРОЕНИЯ\, Чистильщики\ — локальные рабочие папки инженера.

## Порты стека на машине
11434 Ollama (только где установлен, флаг IS_SERVER), 8080 CREOSON, 8000 copy-server;
8765 — агент, ОДИН на всё КБ, живёт на frezer-4.

## Машины флота (живой факт fleet_trails на 15.09.2026)
FREZER-3, FREZER-4, KONSTRUKTOR-2, VALERIY.

## Запреты (нарушение = вылеты и потери, проверено на себе)
- Не класть на Z: трейлы, TEMP, сессию creoson, лицензию.
- Не класть общий config.pro на D: кроме аварийной копии без строк Z:.
- Не гонять robocopy /MIR по папкам с локальными данными (правило 4.12):
  зеркало удаляет «лишние» локальные файлы как мусор.
- Не поднимать creoson из сетевой папки: JVM и JLINK живут только локально.
- Не изобретать окна и пути заново: источник истины по старту — этот скилл
  и живой CREO-START.bat на Z:.
  
  ## Раны и лечения (издание 2, 15.09.2026)
- traceback.log на Z:\START-STD — нативный краш-дамп Creo (модули baselibmt, coretools_sh),
  НЕ питон. Причина: CREO-START делал cd /d %STD% перед стартом Creo, рабочая папка Creo
  была на шаре. Лечение v16: cd /d D:\PTC\CREO-LOCAL-SETUP\TEMP перед стартом Creo.
- ollama.log распух до 35 МБ: ротация срабатывает только в момент старта CREO-START.
  Лечение: ручная обрезка командой ниже плюс ротация при каждом старте в v16.
- Кракозябры в батнике и консоли: файл сохранён в UTF-8, cmd читает в cp866/cp1251.
  Лечение v16: батник стопроцентно ASCII, кодировка больше не имеет значения.
- copy /Y в PowerShell не работает (это синтаксис CMD): в PowerShell используй
  Copy-Item -Force или cmd /c copy /Y ...
- config.pro ссылается на локальные TEMP, TEMP\trails, last_session: CREO-START v16
  создаёт их при каждом старте (mkdir цепочкой); на чистой машине каркас
  CREO-LOCAL-SETUP создаёт STIRKA.BAT до первого запуска Creo.
- Живые машины флота по fleet_trails на 15.09.2026: FREZER-3, FREZER-4, KONSTRUKTOR-2, VALERIY.
- netdiag\<МАШИНА>.log: адаптеры, net use Z:, пинг сервера, запись/чтение 1 и 100 МБ
  (netdiag.ps1, вызов в хвосте CREO-START под защитой if exist).
- hs_err_pid*.log в папке creoson пусты на 15.09.2026: после переезда на локальный путь
  и устранения двойного запуска JVM больше не падает.

## ПОИСК УСТАНОВКИ CREO — ПОРЯДОК ИСТОЧНИКОВ (02.10.2026, живая проверка)
`D:\PTC\CREO12` и `D:\PTC\CREO13` — **имена задаёт человек**, программа создаёт внутри своё:
```
D:\PTC\CREO13\Creo 13.4.1.0\Parametric\bin\parametric.exe   ← ИСПОЛНИТЕЛЬ (46 415 840 б)
D:\PTC\CREO13\Creo 13.4.1.0\Common Files\                    ← x86e_win64\lib\pfcasyncmt.dll, text\java\pfcasync.jar
```
Искать установку — **по порядку** (решение владельца 02.10.2026):
1. **Рекурсивный поиск признака `…\Parametric\bin\parametric.exe`** — главный и универсальный способ:
   от `<буква>:\PTC\`, `<буква>:\Program Files\PTC\`, `<буква>:\Program Files (x86)\PTC\` и корня диска,
   на **всех локальных дисках**, глубина до 5 уровней. Чистый поиск: не зависит ни от имён папок,
   ни от реестра, ни от чужих батников. Человеческое имя (`CREO12`, `CREO13`) не ищется никогда.
2. **Реестр `HKLM\SOFTWARE\PTC\PTC Creo Parametric\<версия>`** → `InstallDir` + `CommonFilesLocation`
   — быстрый ярлык. Ветка = версия, веток может быть несколько (12.4.2.0 и 13.4.1.0) — брать все.
3. **`CREO-START.bat` на Z: — НЕ источник истины.** Это самописный батник владельца, он есть
   только на его машине. Использовать как **частный случай**: если файл уже прочитан и в нём
   `set CREO_EXE=…` — это подсказка, какой версией КБ пользуются (живой факт 02.10.2026:
   `CREO_EXE=D:\PTC\CREO13\Creo 13.4.1.0\Parametric\bin\parametric.exe`), но инструмент
   **не обязан** его читать и работает без него.
Грабля: скан с фиксированной вложенностью (`PTC\<имя>\Parametric\bin`) находит 0 установок,
если установщик сделает глубже — искать надо **рекурсивно по признаку-файлу**, а не по имени папки.
Рабочий инструмент с этим поиском: `D:\AI\tools\agent\creo_pdf\creo_pdf_env.py --find-all` (0,7 с на 7 дисках).

## Версия, start-in и папка крахов (17.09.2026)
- Актуальный общий запуск: **CREO-START v17** (упоминания v15/v16 выше — история).
- `config.pro` читается Creo из **start-in папки**: cwd старта Creo = `Z:\PTC\CREO-START\START-STD`,
  поэтому локальные пути (TEMP, trails, last_session) в ней указывают на `D:\PTC\CREO-LOCAL-SETUP` каждой машины.
- Папка скиллов крахов переименована: теперь `D:\AI\repo\crash\` (папки `ВЫЛЕТЫ` больше нет,
  проверено 17.09.2026); конституция — `crash\SKILL_crash_constitution.md`.

## ЗАПУСК CREO ДЛЯ АГЕНТА — СКРЫТО (слово владельца 22.12.2026)
- **Окна Creo у пользователя не появляются.** Агентские прогоны — только скрытый старт.
- `CREO-START.bat` / `Creo_LOCAL.bat` в конце делают `start "" "%CREO_EXE%"` — это ВИДИМОЕ окно;
  для фоновой работы агента их не использовать (CREO-START ещё и открывает браузер и агента).
- Скрытый старт (живой прогон 22.12.2026):
  `Start-Process "D:\PTC\CREO13\Creo 13.4.1.0\Parametric\bin\parametric.exe" -ArgumentList '-g:no_graphics -i:rpc_input' -WorkingDirectory "Z:\PTC\CREO-START\START-STD" -WindowStyle Hidden`.
  Факт из `std.out`: `Running Pro/Engineer in no_graphics mode.  No windows will be displayed`.
- **Рабочий каталог (start-in) — только `Z:\PTC\CREO-START\START-STD`**, не локальный кэш:
  `CREO-START.bat:39` вычищает из кэш-копии `config.pro` все строки с `Z:`, то есть **search paths**;
  со стартом из кэша сборка не находит компоненты → пустой VRML (0 граней, 0 Inline), хотя деталь
  с гранями экспортируется. Живой прогон 22.12.2026: старт из START-STD дал 11 VRML деталей
  25–130 КБ и главный `.asm.wrl` 9,9 КБ с 20 `Inline`.
- **Оба ключа обязательны для J-Link:** `-g:no_graphics` (без окна) + `-i:rpc_input` (J-Link-сервер).
  Без `-i:rpc_input` `creo_export` даёт `XToolkitNotFound` (живой прогон 22.12.2026;
  подтверждение — `API\SKILL_creo_jlink_direct.md` §факты 18.12.2026).
- **Признак живой сессии:** процессы `nmsd` + `pro_comm_msg`; в no_graphics `xtop`/`parametric`
  в списке может отсутствовать — судить по `pro_comm_msg` и по ответу `creo_export.bat` (см. `API\SKILL_creo_jlink_direct.md`).
- Снимать сессию адресно по PID (`Stop-Process -Id`), не по имени.
- Перед экспортом убедиться, что сессия ПОДНЯЛАСЬ: иначе J-Link даёт `XToolkitNotFound`,
  а `mesh_builder.build(precise=True)` молча возвращает `None`.

## ГРАФИЧЕСКИЙ СЕАНС ДЛЯ РАСТРА (22.12.2026; исправлено 23.12.2026: окно должно быть ВИДИМО)
- Растр (`ExportCurrentRasterImage`) требует показанной модели в окне ⇒ `-g:no_graphics` не годится.
- ~~Рабочий вариант: `-WindowStyle Hidden`~~ — **ОПРОВЕРГНУТО 23.12.2026 (Этап 1 рендера): скрытое окно даёт артефакт кадра**
  (пустая UI-рамка ~385×25 px в оконных координатах + смещение модели; рамка не зависит от модели). Пример: `VGM_1383_00`
  и `VGM-1381-00-SB` — одна и та же рамка в одних координатах. Подробности — `Creo\API\SKILL_creo_jlink_raster_render.md`
  §«ЖИВЫЕ ФАКТЫ 23.12.2026 — ЭТАП 1».
- **Правильный вариант для растра: старт БЕЗ `-WindowStyle Hidden`** —
  `Start-Process "D:\PTC\CREO13\Creo 13.4.1.0\Parametric\bin\parametric.exe" -ArgumentList '-i:rpc_input' -WorkingDirectory "Z:\PTC\CREO-START\START-STD"`:
  окно видно, `xtop` с `MainWindowHandle≠0`, J-Link работает, TIFF чистый. Скрытое окно потом не показать
  (`ShowWindowAsync(1/3/9/5)=True` при `IsWindowVisible=False`, синхронный `SetWindowPos` вешает вызов) — только закрыть по PID и стартовать заново.
- Одна лицензия: перед сменой режима снять текущую сессию адресно по PID (xtop/parametric/pro_comm_msg/nmsd),
  затем поднять новый режим. Два Creo одновременно не запускать.
- **ЗАПРЕЩЕНО глобально скрывать окна Creo пользователя** (слово владельца 23.12.2026): нельзя перебирать чужие окна и гасить их
  (`EnumWindows`+`ShowWindow`, сторож `hide_guard.py` — удалён из практики). Скрытность обеспечивается **только запуском
  собственного процесса** (`Start-Process -WindowStyle Hidden` / offscreen) — свои окна не показываем; чужие не трогаем.- 🔴 **Зависание GUI (24.12.2026):** после headless-экспериментов (SetCurrentViewTransform, CurrentViewRotate, частые рестарты) окно Creo может не закрываться даже из диспетчера (GUI-поток в модальном состоянии). Лечение: Stop-Process -Id <xtop PID> -Force, затем при необходимости parametric.exe по PID; 
msd.exe (лицензионный демон) не трогать. Запускать Creo только видимым -i:rpc_input, скрытые/частые перезапуски — источник зависаний.
