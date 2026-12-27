# SKILL_creo_creoson_sessions_workdirs (reference)

> Нарезка F-3 (проход 10, 27.12.2026): main [SKILL_creo_creoson_sessions_workdirs.md](../SKILL_creo_creoson_sessions_workdirs.md) — оглавление и якоря; сюда перенесено дословно (фактически: §3–§5).

- `creo:pwd` → текущая рабочая папка Creo (в пробе: `D:/AI/ПРОБА/23-1017GRI 2кап…''/`).
- `creo:cd {dirname}` → сменить рабочую папку (возвращает новый dirname). НЕ перепривязывает
  уже загруженные модели: `file:open` по имени из сессии отдаёт модель ИЗ ПАМЯТИ (факт 16.09).
- `creo:list_dirs {dirname}` → подпапки рабочей папки (в пробе 3: `23-1017GRI-otlivka`,
  `Для литейщиков`, `Сборки`).
- `creo:list_files {filename}` → файлы рабочей папки. **Параметр называется `filename`**
  (не `file`!): без параметра и с `"*"` → 51 файл, с `"*.asm"` → 14 сборок. Вызов `file:"*"`
  даёт ПУСТО — это не «папка пуста», а неверное имя параметра.
- `creo:mkdir`, `creo:rmdir`, `creo:delete_files` — файловые операции (ПИШУЩИЕ, под согласование).
- `server:pwd` — только на эндпоинте **`/server`** (не `/creoson`): рабочая папка самого
  creoson (`D:/PTC/CREO-LOCAL-SETUP/creoson` в пробе), от сессии не зависит.
- Правило дома: модель ищется в рабочей папке и путях поиска (`search_path`), а не по диску;
  всё, что вне рабочей папки, подтягивается копированием (см. SKILL_copy_rename).

- По рабочей папке: `creo:list_files {filename:"*маска*"}`. Расширения: `.asm` сборка,
  `.prt` деталь, `.drw` чертёж, `.frm` формат листа, `.lay/.sec` компоновка/сечение.
- В сессии: `file:list` → модели, открытые в Creo; `file:get_fileinfo {file}` → `dirname`
  (откуда загружена — единственный надёжный способ поймать подмену папки) + `revision`;
  `file:exists`, `file:open {file, dirname, display}`.
- Состав и семейства: `bom:get_paths {file, paths, skeletons}`; `file:has_instances`,
  `file:list_instances {file}`, `familytable:list_tree {file}`.
- Чертёж: `drawing:list_models {drawing}` (какая модель связана), `drawing:get_cur_model`.
- Конфиг Creo: `creo:get_config {name}` — живые значения `trail_dir`
  (`D:\PTC\CREO-LOCAL-SETUP\TEMP\trails\`), `start_model_dir` (`…\CREO-START\НАСТРОЙКИ\ШАБЛОНЫ\`),
  `pro_group_dir`, `last_session_directory_path`; несуществующий ключ → `values: []` без ошибки.
- Дом: индекс `models`/`files` (инструменты `models_find`, `models_where`), реестр PDF-пар
  `/pdfregistry` (вердикты «актуален / устарел / нет pdf» — не изобретать заново).

- Сессия и папки: `pfcGetCurrentSession()`, `session.GetCurrentDirectory()`,
  `session.ChangeDirectory(dir)`, `session.GetModelFromFileName(name)`,
  `session.RetrieveModel(descriptor)`, `session.EraseUndisplayedModels()`.
- Списка моделей сессии у Creo.JS нет (только окна и `ListItems`) — поэтому источник истины
  по сессии в доме: CREOSON `file:list`.
