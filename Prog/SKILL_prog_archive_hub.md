---
name: prog_archive_hub
system: programming
description: Домашний умный архив: дедуп по SHA-256, манифест снимка, GFS-ротация, verify, restore только в PROBA. Use when: архивировать, резервная копия, бэкап, снять снимок, восстановить файл из архива, дедупликация, проверка контрольных сумм.
when: архивирование, бэкап, restore, контрольные суммы, GFS, дедупликация
priority: high
date: 20.12.2026
---

# SKILL_prog_archive_hub — умный архив дома (V1)

**Домен:** `Prog\` (инструменты дома). Программа: `D:\AI\tools\agent\archive_hub\`.

## 1. Привычки
1. **Один дом данных:** хранилище — `D:\AI\backup\archive_hub\` (`blobs\`, `manifests\`, `index\archive_hub.sqlite`), настройки — `settings\archive_hub_settings.json` (`settings_version`), лог — `D:\AI\tmp\log\archive_hub\`. Ни `data\`, ни `store\` не попадает в git (свой `.gitignore`).
2. **Дедуп по контенту, а не по имени:** файл → SHA-256 → blob; повтор неизменённого файла = 0 байт. Манифест снимка хранит `rel/size/sha/mtime` + `manifest_sha256`.
3. **refcount — закон.** blob удаляется только при `refcount == 0`; `gc` по умолчанию `--dry-run`, удаление только по `--do` со словом владельца (`.clinerules` §4.1). Нельзя «почистить место» раньше ротации.
4. **GFS считается по живым манифестам:** recent 10 / daily 14 / weekly 8 / monthly 6; decrement refcount при удалении манифеста, затем gc. Ротация не должна удалять blob, на который есть ссылка из оставшегося снимка.
5. **Restore — только в изолированную папку** `D:\AI\PROBA\archive_restore\<stamp>\`; выход за `restore_root` = ошибка, а не «разрешение». Никогда поверх оригиналов.
6. **Проверка после упаковки обязательна:** `verify` пересчитывает SHA-256 каждого blob; `verify_manifest` сверяет хэш манифеста по содержимому без поля `manifest_sha256`.
7. **Статистика — счётчиком:** экономия = logical vs stored; числа берутся из БД/счётчика, не «глазами».
8. **Профили:** `code` (tools/repo/ЭСТАФЕТЫ/agent_settings с исключениями `*.exe *.dll *.aar *.apk jdk17* chrome_profile* dist __pycache__ node_modules .git plm_reader\db`), `settings` (лёгкие базы и конфиги), `folder` (произвольная папка + `export` в `.zip`).
9. **Многогигабайтные БД-снапшоты в архив не берутся** (`max_file_mb`); PLM-БД ротирует `plm_reader` (`backup_keep`) — архив не дублирует её.

## 2. Инструменты
- библиотека `hub_lib.py` (лок `.write.lock`, `run/rotate/gc/verify/restore/export/list`);
- CLI `archive_hub.py` (`run`, `list`, `verify`, `restore`, `export`, `gc`);
- пульт `hub_pult.py` (порт из настроек, кнопка README) + `archive_hub_api.py` (`api\in|out`, write-команды с `apply` + обязательный `idem_key` и сквозной `trace_id` — `CORE\references\ETALON_V3.md`, разделы 5 и 7);
- `.bat` — тихий старт пульта по `Python\SKILL_python_hidden_run.md`.
- `hub_daily.py` + `archive_hub_daily.bat` — тихий ежедневный снимок `code` + `settings`: задача `archive`
  в `night_tasks` планировщика дома (`agent_sched.py`), запуск `pythonw.exe` с `CREATE_NO_WINDOW`,
  вывод только в лог.
- **Гейт Закона №7:** класс Р с объявленными в `tool.json` командами обязан иметь `*_api_adapter.py`
  с `build_api(base_dir=...)`, иначе `dev\bridge_check.py` на pre-push падает («нет *_api_adapter.py»)
  и `git push` не проходит. Каркас `*_api.py` сам по себе гейт не проходит.

## 3. Крах-протокол
- `UNIQUE constraint failed: snapshots.stamp` — два снимка в одну секунду: штамп получает счётчик `_N`; не «чинить» через `INSERT OR REPLACE` — теряется порядок GFS.
- `Duplicate name` в zip — `rel` строится от корня, разные корни дают одинаковые короткие имена; `rel` обязан начинаться с метки корня (`label/...`), а файлы из `files` — с `files/`.
- `InvokeMethodOnNull` при сверке манифеста — манифест пишется с `indent=1`, `sha` на отдельной строке; сверять через JSON, а не через `-split` по строке.
- `-Filter *.db` в PowerShell работает по 8.3-коротким именам (ПРЕДПОЛОЖЕНИЕ) и может захватить `x.db-shm`,
  `x.db.schema_snapshot.json` — считать расширение по `.Extension` и суммировать **одним проходом** по одним
  и тем же объектам (`Prog\SKILL_prog_count_files_template.md`).

## 4. Проба
`python checks\test_archive_hub.py` (13 проверок на изолированной копии: дедуп, инкремент, verify, manifest-hash, restore, guard пути, GFS, gc dry/do). Ожидаемо: все PASS, `new_blobs=0` на втором прогоне.

**Живая приёмка пульта (Этап 7):** `console.error == 0` измеряется браузером. Если Playwright не установлен,
рабочая замена — headless Chrome с **изолированным** `--user-data-dir` в урне (профиль моста не трогать),
`--virtual-time-budget` для выполнения JS: проверять (1) отсутствие строк `CONSOLE(...ERROR)`,
(2) что таблица снимков заполнена JS, (3) текст статуса после `fetch`. Плюс статический гейт JS:
вытащить `<script>` в файл урны и `node --check` (node не парит embedded-JS внутри HTML).

## 5. Связи
- `CORE\CULTURE_files.md` — адрес архивного хранилища и его срок жизни;
- `Prog\SKILL_prog_tool_template.md` — три руки, настройки, версия в трёх местах;
- `Prog\SKILL_prog_settings_audit.md` — где реально читаются настройки;
- `Python\SKILL_python_hidden_run.md` — тихий запуск пульта;
- `CORE\SKILL_core_parallel_legs.md` — коммит archive_hub только по pathspec.
