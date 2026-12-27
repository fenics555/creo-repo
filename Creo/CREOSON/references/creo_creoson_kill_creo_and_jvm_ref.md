# SKILL_creo_creoson_sessions_workdirs (reference)

> Нарезка F-3 (проход 10, 27.12.2026): main [SKILL_creo_creoson_sessions_workdirs.md](../SKILL_creo_creoson_sessions_workdirs.md) — оглавление и якоря; сюда перенесено дословно (фактически: §8–§10).

- `connection:kill_creo` убивает `xtop.exe`+`nmsd.exe` по имени (ВСЕ инстансы) И рвёт JLINK:
  после пробы в каталоге creoson появились `hs_err_pid11660.log` (11:37:29) и
  `hs_err_pid20964.log` (11:41:40) — JVM падает нативным крахом PTC при следующем
  `is_creo_running`/connect; в `logs\json.log` последний запрос ушёл БЕЗ ответа.
  Вывод: после `kill_creo` перезапускать ОБА конца — Creo (лаунчером) и creoson (`ctl.py up`, 8080).
- Пока Creo мёртв, `is_creo_running` сам по себе рискован: именно на нём JVM и падал.
  Безопасный порядок: сначала поднять Creo, потом спрашивать состояние.
- `connection:start_creo` в доме: обёртка `nitro_proe_remote.bat` создана 18.09.2026 в
  `D:\AI\PROBA\23-1017GRI` (`cd /d D:\AI\PROBA\23-1017GRI` + `start "" parametric.exe`). *(исторический пример, файла может не быть)*
  Живые ответы API: при живом Creo — `"Creo is already running"`; чужое имя файла —
  `"You may only specify 'nitro_proe_remote.bat' for the startCommand parameter"`.
- Убить ОДИН нужный инстанс средствами CREOSON НЕЛЬЗЯ (kill бьёт по имени = все). Путь:
  1) определить прицепленный инстанс сверкой `creo:pwd` + `file:list` с ожиданием;
  2) закрыть ЧУЖОЙ процесс адресно: `Stop-Process -Id <pid>` (PID — из `Get-Process xtop`);
  3) `connection:stop_creo` закрывает ТОЛЬКО прицепленный Creo — в доме без прямого слова
     пользователя не вызывать (это может быть его рабочая сессия).
- Признак «сессия ещё не готова» (Creo стартует): `connect` проходит, но `creo:pwd` = `null`,
  `list_files` = 0, `file:list` = 0. Это НЕ ошибка: подождать и повторить, а не «лечить».
- Правило дома (после двух потерянных сессий инженера): `kill_creo` не применять;
  адресное убийство — только `Stop-Process` по PID, и только по слову пользователя.

Полигон: свои папки `D:\AI\PROBA\23-1017GRI` и `D:\AI\PROBA\creo2` с маркерами *(исторический пример, файла может не быть)*
`marker_creo1.txt` / `marker_creo2.txt`; на Z: не ходили; согласие пользователя получено.
1. **`connection:start_creo` РАБОТАЕТ** (первая успешная проба дома): обёртка
   `nitro_proe_remote.bat` (`cd /d D:\AI\PROBA\23-1017GRI` + `start "" parametric.exe`), *(исторический пример, файла может не быть)*
   вызов `{start_dir, start_command:"nitro_proe_remote.bat", retries:0}` → `{"error": false}`,
   через ~20 с поднялся `xtop` (PID 8292, 13:12:28). При живом Creo тот же вызов отказывает:
   `"Creo is already running"`.
2. Второй инстанс поднят НАПРЯМУЮ (обёртка в `D:\AI\PROBA\creo2`) — два `xtop` (8292 и 21940). *(исторический пример, файла может не быть)*
3. **Привязка определяется только фактами**: `creo:pwd = D:/AI/PROBA/23-1017GRI/` и в *(исторический пример, файла может не быть)*
   `creo:list_files` виден `marker_creo1.txt` → CREOSON держит инстанс №1; второй ему не виден.
4. **Адресное убийство работает и безопасно**: `Stop-Process -Id 21940 -Force` убрал ТОЛЬКО
   второй инстанс; CREOSON (8080) остался жив, `is_creo_running: true`, `creo:pwd` не изменился.
   Это правильный путь вместо `kill_creo` (тот бьёт по имени процесса = все инстансы).
5. **Скрытый запуск Creo документирован официально** (подсказка пользователя, проверено в PDF):
   `vbug.pdf` стр.28-29, для асинхронного старта —
   `cAC.Start(путь + " -g:no_graphics -i:rpc_input", ".")`, где **`-g:no_graphics`** отключает
   графику, **`-i:rpc_input`** включает RPC-ввод. Для дома: добавить оба ключа в
   `nitro_proe_remote.bat` → Creo без окна, рабочая станция не загружается окнами.
   Рядом в `creojsug.pdf` есть режим `MODELCHECK_NO_GRAPHICS — batch mode`.
   **ЖИВАЯ ПРОБА 19.09.2026**: запуск обёртки с ключами дал новый `xtop` PID 4152, и его
   командная строка прямо содержит ключи: `xtop.exe -g:no_graphics -i:rpc_input -ppid 4720`
   (у обычных инстансов 8292/7872 ключей нет). Скрытый Creo работает.
   ⚠️ `MainWindowHandle` для проверки «скрыт/не скрыт» НЕ годится: у всех трёх инстансов он 0
   (моя сессия не видит их окна) — единственный надёжный признак скрытого режима это CommandLine.
8. **Часы машины скачут** (важно для приёмок): у процесса, запущенного около 16:20, `StartTime`
   показал `11:51:46`, а логи в тот же период писали 11:55 и 16:15. Значит трёхчастная приёмка
   рестарта «StartTime процесса больше mtime правленого файла» может ложно падать: при явном
   расхождении часов сверять ещё и PID/содержимое лога, а не только время.
6. **Что роняет JVM**: `kill_creo` (рвёт JLINK) и **любой запрос при мёртвом Creo**:
   `hs_err` 18.09 (`rtlcoremtz.dll`), 19.09 11:55 (`ntdll.dll`) — оба `EXCEPTION_ACCESS_VIOLATION`
   в потоке `HTTP-Dispatcher`; после падения лечится `ctl.py up` (8080 → новый PID).
7. Наблюдение: `Get-Process xtop` в моей сессии отдавал RAM 18-19 МБ вместо ~530 МБ
   (урезанные права) — честные цифры брать из `tasklist`/`Get-CimInstance`.

Полигон `D:\AI\PROBA`. Живой факт: при **двух** запущенных Creo (инженер `xtop 1044` +
полигон `xtop 5732`) свежий creoson2 (`D:\PTC\CREO-LOCAL-SETUP\creoson2`, `setvars.bat`
`JSON_PORT=8081`) на `connection:connect` вернул дословно
`{"status":{"error":true,"message":"Unable to connect to Creo; more than one instance of Creo is running"}}`,
затем HTTP-соединение оборвалось, а **JVM упал нативно** (`hs_err_pid16084.log`, 22.09 14:55:40).
При этом УЖЕ привязанный creoson (8080) продолжал отвечать на своём инстансе.
ВЫВОД: CREOSON не выбирает инстанс Creo; новый creoson при 2+ Creo не подключается и падает.
Полигонные пробы допустимы только при РОВНО ОДНОМ Creo в системе.

### Полигонный Creo с конфигом (проверенный приём)
1. `config.pro` кладётся в **start-in папку** — туда, куда делает `cd /d` обёртка запуска
   (`D:\AI\PROBA\23-1017GRI\nitro_proe_remote.bat`); источник — локальный КБ-конфиг *(исторический пример, файла может не быть)*
   `D:\PTC\CREO-LOCAL-SETUP\CREO-LOCAL-START\config.pro` (строки `Z:` уже вырезаны).
2. Запуск: `cmd /c "D:\AI\PROBA\23-1017GRI\nitro_proe_remote.bat"` (внутри `start "" parametric.exe`). *(исторический пример, файла может не быть)*
3. ПРИЗНАК, ЧТО КОНФИГ ПРОЧИТАН (read-only проверка): новый трейл появляется в `trail_dir`
   из конфига (`D:\PTC\CREO-LOCAL-SETUP\TEMP\trails\trail.txt.N`), а НЕ в папке старта; в трейле
   видна загрузка модулей из конфига (Vericut `cgtproev` по `protkdat`, AFX по `afx_enabled`).
   Живая проба 22.09.2026: `trail.txt.1069` от PID 5732, start 14:54:49 — Vericut/AFX на месте.
4. ПОЛНЫЙ МАТЧ БЕЗ КОПИРОВАНИЯ (22.09.2026): положить в start-in папку полигона БОЕВОЙ
   `config.pro` (`Z:\PTC\CREO-START\START-STD\config.pro`, 17 КБ) — он ссылается на общие
   `Z:`-ассеты (шаблоны, `MY_ESKD.dtl`, шрифты, форматы), а TEMP/trails у него уже локальные
   (`D:\PTC\CREO-LOCAL-SETUP\TEMP`). Тяжёлые ассеты (`НАСТРОЙКИ` 431 МБ, `Libraries` 14 ГБ)
   НЕ копировать — читаются с `Z:` напрямую. Проверено: `template_solidpart` =
   `Z:\...\НАСТРОЙКИ\ШАБЛОНЫ/mm_part.prt`, `drawing_setup_file` = `Z:\...\configs/MY_ESKD.dtl`,
   `pro_font_dir` = `Z:\...\ШРИФТЫ_CREO\text\russian\`. Правило пользователя 22.09:
   `Z:\PTC\CREO-START` — читать можно, писать нельзя.
5. Закрытие СВОЕГО лишнего инстанса — адресно `Stop-Process -Id <pid>` (по `Get-Process xtop`);
   после закрытия система возвращается к одному Creo, и creoson снова связывается штатно.
