# SKILL_creo_creoson_sessions_workdirs (reference)

> Нарезка F-3 (проход 10, 27.12.2026): main [SKILL_creo_creoson_sessions_workdirs.md](../SKILL_creo_creoson_sessions_workdirs.md) — оглавление и якоря; сюда перенесено дословно (фактически: §1–§2).

Справка-источник: `D:\PTC\CREO-LOCAL-SETUP\creoson\web\functions.html` + `…\jsonSpecs\*.json`.
Пробы выполнены при **двух запущенных Creo** (xtop PID 4488 и 13076) и одном JVM creoson (PID 11660).

Живой факт: два вызова `connection:connect` дали **разные** sessionId (`-69625…` и `-22867…`),
но **оба видят один и тот же Creo**: `creo:pwd` одинаков (`D:/AI/ПРОБА/23-1017GRI 2кап…''/`),
`file:list` одинаков (14 моделей). Значит:
- sessionId — это **ручка сессии CREOSON**, а НЕ выбор инстанса Creo;
- один JVM creoson держит JLINK-подключение к **одному** Creo; второй запущенный Creo
  этому серверу недоступен (нужен второй creoson на своём порту);
- `connection:disconnect` убивает ТОЛЬКО свою ручку: после disconnect B `creo:pwd` с B
  → `No session found`, а с A → по-прежнему `error:false`;
- `connection:is_creo_running` — sessionId **опционален и игнорируется** (спека), вернул
  `{"running": true}` без ручки; он же «дотягивается» новым подключением, если связи нет.
- Как понять, к какому Creo прицеплен: сверять `creo:pwd` + `file:list` с ожиданием
  (какая папка, какие модели обязаны быть). Если ожидаемого нет — автоматика смотрит
  в другой инстанс: правило дома «один Creo на машину» (CREO-START поднимает один).

- `connection:start_creo {start_dir, start_command:"nitro_proe_remote.bat", retries, use_desktop}`
  — запускает ВНЕШНИЙ .bat (имя ограничено списком: `nitro_proe_remote.bat`), затем пытается
  подключиться: пауза 3 с, между попытками 10 с; **если после старта Creo показывает диалог,
  он может упасть — тогда `retries: 0`**; при `use_desktop` в .bat обязателен `cd` в нужную папку.
- `connection:stop_creo` — корректно выйти из подключённого Creo (без подключения — ничего).
- ⚠️ `connection:kill_creo` — убивает `xtop.exe` и `nmsd.exe` **по имени процесса**,
  то есть ВСЕ запущенные Creo. В работе с живой сессией инженера не вызывать.
- Своя обвязка дома: `setvars.bat` (создаёт только CreosonSetup.exe; без него
  `creoson_run.bat` падает «The setvars.bat file does not exist»), `creoson_run.bat`
  собирает classpath из локальных jar + `%PROE_COMMON%\text\java\pfcasync.jar`,
  `JAVA_HOME` = Temurin 25 (creoson 3.0.2 под Creo 13), `JSON_PORT=8080`;
  подъём — `D:\AI\tools\agent\ctl.py up` (только недостающее).
