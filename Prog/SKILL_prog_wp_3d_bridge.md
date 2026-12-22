---
name: prog_wp_3d_bridge
system: Prog
description: Use when: «Мост на сайт» steklosfera33.ru — синхронизация каталога и .s3d (S3D4) с WordPress, PHP-сниппет Code Snippets, приёмник по токену, веб-пульт 8770, портативность на шаре Z:.
when: мост на сайт, steklosfera33, WordPress, wp-json, Code Snippets, ACF, model_3d_s3d, catalog_3d_sync, каталожный шифр, STEKLO3D_SYNC_TOKEN, портативный пульт
priority: high
date: 22.12.2026
executor: Kilo
---

# Мост на сайт (steklosfera33.ru / WordPress) — V4, 21.12.2026

Закон — `D:\AI\.clinerules` (§3.2 свежая цитата, §4.2 `Z:` — только с разрешения владельца).
Карта — `SKILL_index.md`. Плеер/S3D4 — `Prog\SKILL_prog_3d_viewer_edges.md` (дом канона камеры и 1:1).

## 1. Дом файлов (шара, портативный контур)
- `Z:\PTC\Каталоги (сборки, деталировка...)\000_АВТОМАТИЗАЦИЯ\` — ДВА сниппета `WP_СНИППЕТ_API_МОСТ.php` (№1, серверный API) и `WP_СНИППЕТ_3D_ПЛЕЕР.php` (№2, визуальный плеер), `catalog_3d_sync.py`, `ЗАПУСК_МОСТ_НА_САЙТ.bat`, `site_bridge_config.json`, `README_3D_САЙТ.txt`.
- Портативность (слово владельца 20.12.2026): нет жёстких путей `D:\`; пути — только относительно скрипта (`Path(__file__).parent`, config `catalog_root: ".."`); Python-зависимости — только stdlib (`urllib.request`, `http.server`, `json`, `pathlib`) без pip; bat находит Python probe-порядком (`py -3` → `python` → `if exist` сетевой pythonw), открывает `http://127.0.0.1:8770`.

## 2. ФАКТ доступа (20.12.2026, GET-пинги)
- База `https://steklosfera33.ru/` = 200; `/wp-json/` = **404** (по редиректам тоже 404); `wp/v2/posts`, `wp/v2/types`, `acf/v3/products` — 301→404. Анонимный REST API недоступен.
- Поэтому основной путь моста — НЕ REST, а приёмник в PHP-сниппете (он работает даже при отключённом `/wp-json/`).

## 3. Сниппет Code Snippets — обязательная форма
- Файл начинается с `/**` без `<?php` (scope Code Snippets); вывод HTML/CSS/JS — только nowdoc `<<<'HTML' ... HTML;` (кавыки обязательны: `$` JS не интерполируется); ноль тегов `?>`/`<?php` внутри — иначе eval-режим ломает сниппет (проверено скриптом: `?>`=0, `<?php`=0, скобки 177/177, nowdoc 3/3, UTF-8 без BOM).
- Приёмник: `const STEKLO3D_SYNC_TOKEN` (L9), хукос `admin_post_nopriv_steklo3d_sync`/`admin_post_steklo3d_sync`+`init` с guard-флагом, проверка `hash_equals` по `X-Steklo-Token` → 403; POST multipart `code`+`file`; товар CPT `products` по ACF `catalog_number`, фолбэк title/slug; `media_handle_sideload()`; запись в `model_3d_s3d` (`update_field`/`update_post_meta`); JSON-ответ со ссылкой на товар.
- ФАКТ 21.12.2026 (изоляция): кнопка переименована в «3D-модель (интерактив)» (`type="button"`, handler на capture с `e.stopPropagation()` — галерея рендеров темы не перехватывает); CSS+JS `wp_footer` выводятся только при `is_singular('products')` (селекторы — только `.steklo3d-*`, глобальных тегов темы нет); токен зашит: `ZgQcGTofLDRCnuaVmEtXLtWeEjrYWvAo`.
- Приёмник бэкапа `action=steklo3d_backup` (тот же токен, POST): `mode=db` — SQL-дамп всех таблиц `$wpdb` → `.sql.gz` (`gzopen wb9` chunk); `mode=files` — ZipArchive: активная тема + `wp_snippets`→`snippets.json` + `uploads` (исключая `cache/`, `updraft/`, `backup*`, файл >8 МБ, entries >8000); ответ — attachment + заголовок `X-Steklo-Sha256` (для сверки на ноге).

## 4. Синхронизатор `catalog_3d_sync.py` (V2, 21.12.2026)
- Режимы: CLI `--code ШИФР`, `--all`, `--dry-run`, `--backup`, `--web` (пульт `0.0.0.0:8770`).
- Скан ВСЕЙ продукции (фильтр `DF-401-*` убран): все разделы каталога (24), папки продукции — прямые дети раздела или верхний уровень, если имя похоже на шифр (`CODE_RE`); служебное исключено (`SERVICE_RE`: `000_`, архив, `_old`, `old`). ФАКТ счётчика 21.12.2026: **325 папок продукции**, `.s3d` в 7.
- **Белый список (слово владельца 21.12.2026 — автоматических правил по знакам `+`/`-` нет, разделы выбираются вручную):** `allowed_sections` в `site_bridge_config.json`; пульт, CLI `--all` и пакетная отправка сканируют/отправляют строго перечисленное; пустой список — ничего. Эталон `["DF Держатели форм +"]` → 59 строк (дети раздела без служебного `000_...`).
- Панель пульта «Настройка разделов (белый список)» (`<details>`): чекбоксы всех папок 1-го уровня (кроме `000_*`) + кнопка «Сохранить выбранные разделы» → POST `/config` → `urllib.parse.parse_qs` (form-urlencoded: пробел=`+`, поэтому `+` в имени только как `%2B` — декодируется верно) → запись `CFG_PATH` UTF-8 без BOM.
- Пульт: колонка «Раздел», фильтр по серии (`select`) + поиск по шифру (`input`, client-side), пакетная отправка по текущему фильтру; кнопки бэкапа (`/backup` POST).
- Бэкап: POST на приёмник, сохранение в `backup_dir` (конфиг; на этом ПК `D:\AI\backup\site_steklosfera33`, с другого ПК — relative `backups\` на Z:) в подпапку `<дата>\`; проверка: `X-Steklo-Sha256` против `hashlib.sha256` + gzip-CRC (`gzip.decompress`) / `zipfile.testzip`.
- Исправлен баг V1: `f.stat().size` → `st_size`.
- Разбор заголовка `.s3d` — собственная varint-петля (зеркало `mesh_codec.py:101–130`), импорт `mesh_codec` запрещён (портативность).
- **Грабли:** varint-петля обязана иметь `i += 1` и guard по длине; консольный вывод кириллицы на cp1251 даёт `UnicodeEncodeError` — маркеры в консоли ASCII (`->`), полный текст — в файл. **Грабель 21.12.2026:** в Python ≥3.11 глобальный `(?i)` нельзя внутри альтернативы (`re.PatternError: global flags not at the start`) — только scoped `(?i:...)`.
- Dry-run-эталон (20.12.2026): `DF-401-002.s3d · 125177 B · S3D4 · состояний 2` — сеть не трогается; на 21.12.2026 файл на диске — 125143 B.

## 5. Запуск (порядок)
1) Вставить сниппет в Code Snippets (PHP-тип), задать `STEKLO3D_SYNC_TOKEN`.
2) На Z: заполнить `site_bridge_config.json` (тот же токен).
3) С любого ПК LAN: `ЗАПУСК_МОСТ_НА_САЙТ.bat` → пульт 8770.
4) Пробная синхронизация: `python catalog_3d_sync.py --dry-run --code DF-401-002`, затем реальная отправка (POST) — только по слову владельца.

## 6. Предложения по скиллам (правило №9)
- `Python\SKILL_python_hidden_run.md` / `Prog`: добавить «varint-петли требуют `i += 1` и guard по len»; «ASCII-маркеры в консоли при cp1251».
- `SKILL_index.md`: строка на этот скилл добавлена (20.12.2026).
- Предложение (21.12.2026): в `CORE\SKILL_core_grabli_general.md` — «regex-флаги в Python ≥3.11: только scoped `(?i:...)` внутри альтернативы».

## 7. Факты 21.12.2026 (V2)
- Токен генерирован CSPRNG (`RandomNumberGenerator`) по 64-символьному алфавиту A–Z/a–z/0–9 (`byte % 64`, без bias). Грабель: алфавит <64 символов теряет байты ≥ len (токен укорачивается) — алфавит обязан быть ровно 64.
- Живой токен (PHP L9 + `site_bridge_config.json`): `ZgQcGTofLDRCnuaVmEtXLtWeEjrYWvAo`; `backup_dir` в конфиге.
- Пульт 8770 перезапущен (старый PID снят адресно), GET `/` отвечает: 325 строк, фильтр, поиск, кнопка бэкапа.

## 8. Анти-бот Beget и маршруты (зонды 21.12.2026, ФАКТ)
- Без cookie все `/wp-admin/*` (admin-post, admin-ajax) на `Server: nginx-reuseport/1.30.9` возвращают 200 `text/html` 273 B — JS-челлендж `beget=begetok` (`set_cookie(); location.reload();`). Фронтенд POST `/?steklo3d_api=...` проходит без челленджа.
- С `Cookie: beget=begetok`: `admin-post.php?action=steklo3d_backup` → **403 JSON `{"ok":false,"error":"token"}`** — сниппет на сайте стоит и handler жив. `admin-ajax.php` без cookie-проблемы возвращает `0`, потому что там dispatch только `wp_ajax(_nopriv)_*`, а у нас только `admin_post(_nopriv)_*`.
- Решение: все запросы ноги несут `Cookie: beget=begetok` + `User-Agent: Mozilla/5.0`; PHP-вход — единый `init` приоритет 1 (admin-post ИЛИ `$_GET['steklo3d_api']=sync|backup`) + `while (ob_get_level()) { ob_end_clean(); }` перед отдачей; перед сохранением файла нога проверяет магию (`\x1f\x8b` для `.sql.gz`, `PK\x03\x04` для `.zip`, JSON для sync) и `text/html`/`<500 B` — битое не сохраняется, пишется диагностика.
- Sync при обновлении товара: старый `model_3d_s3d` ID (`get_post_meta`) удаляется через `wp_delete_attachment($old_id, true)` до записи нового.
- Грабель PHP (21.12.2026, ФАКТ 500): `SHOW CREATE TABLE` через `get_row` = объект, `$row[1]` → fatal («Cannot use object of type stdClass as array»), WP отдаёт критическую 500-страницу. Правильно: свойства `Create Table`/`Create View`. Файл-бэкап при этом не создаётся.

## 9. V3: JSON API, журнал, UI (21.12.2026, слово владельца)
- JSON-API пульта: `GET /api/status` (версия/конфиг/статистика/site_ping/последние бэкапы+sha256), `GET /api/items?q&only_s3d=1`, `POST /api/backup {"mode":"all|db|files"}`, `POST /api/send {"code"|"all"}`; журнал `sync_state.json` рядом со скриптом.
- `backup_dir` по умолчанию — relative `backups\` рядом со скриптом (портативность флота, без `D:\`).
- UI V3: карточки, статус связи, панель бэкапов, чип-фильтры (Все/Есть .s3d/Обновлены), живой журнал через fetch; один файл, без CDN. Проверка embedded-JS: выписать `<script>` в файл и `node --check` (встроенный JS node --check не парит — `CORE\SKILL_core_edit_gotchas.md` §35).
- **Грабель Windows (21.12.2026):** `allow_reuse_address` + SO_REUSEADDR позволяет двойной bind 8770 — призрачные старые пульты перехватывают соединения, новые процессы «running», но молчат. Перед проверкой API сверять PID слушателя (`Get-NetTCPConnection -LocalPort 8770`) с PID запуска; снять призрака адресно. Эталон прогона V3: `/api/status` → total=59 s3d=7 site=200; `POST /api/backup files` → 1 788 092 B, sha256 ok, zip test ok.

## 10. V4: два сниппета, push_player, clear_cache (21.12.2026; баттл DeepSeek 5 раундов)
- **Разделение (слово владельца + вердикт DeepSeek):** №1 `WP_СНИППЕТ_API_МОСТ.php` — токен, MIME-фильтры только вокруг `media_handle_sideload`, приёмники `steklo3d_sync|steklo3d_backup|steklo3d_push_player|steklo3d_clear_cache` (admin_post _nopriv/_priv + `init` priority 1 по `?steklo3d_api=`), `while(ob_get_level()) ob_end_clean()`, только JSON. №2 — только кнопка/шорткод `[3d]`/CSS/JS/WebGL при `is_singular('products')`; без токена, маршрутов, MIME.
- **push_player (контракт):** JSON `{snippet|name, snippet_id, content, sha256}` → `{ok,id,name,sha256_before,sha256_after,bytes}`; ошибки 403/405/400 `bad_json`/404/409 `ambiguous`/422 `invalid_code` (`inline_html|brace_mismatch|nowdoc_unclosed`)/500/504. Поиск по `$wpdb->prefix.snippets` (id приоритетно), бэкап прежнего кода в `wp_options steklo3d_snippet_backup_{id}` ДО `$wpdb->update` (`code`+`modified`), `clean_active_snippets_cache` при наличии.
- **Валидация кода (ФАКТ):** хранимый код без php-тега, поэтому `token_get_all("\x3c?php\n" . $code)` — без префикса весь код = `T_INLINE_HTML` (это ответ DeepSeek раунда 1 против формы хранения, поправка принята в раунде 5); баланс `{}` с `T_CURLY_OPEN`/`T_DOLLAR_OPEN_CURLY_BRACES`; парность nowdoc.
- **clear_cache:** JSON `{scope:["autoptimize","wpsc"]}` → `{ok,cleared:{...}}`; `autoptimizeCache::clearall()` в try, `wp_cache_clear_cache()`/`prune_super_cache()`.
- **Плеер №2 (баттл):** `wp_unique_id('steklo3d-')` вместо ID из post_id (иначе дубли при нескольких вызовах), `a.closest('.steklo3d-wrap')` + `wrap.querySelector('.steklo3d-viewer')`, идемпотентный делегированный клик, `<script data-noptimize="1">`, CSS `.steklo3d-wrap .steklo3d-btn` + `appearance:none`.
- **Бэкап (баттл раунд 3):** дедлайн 120 c `<` таймаута ноги 180 c, `register_shutdown_function` unlink tmp, пагинация `LIMIT 1000 OFFSET`, `$wpdb->flush()`, view — только DDL, баг `break` при >8 МБ → `continue` (было PHP:812), проверки `$zip->addFile`/`zip->close`, `Content-Encoding: identity`, пустой файл → 500 JSON.
- **Нога V4:** CLI `--push-player [--player-id N|--player-name "..."]`, `--clear_cache`; `player_snippet_id`/`player_snippet_name` в конфиге; JSON-эндпоинты `POST /api/push_player`, `POST /api/clear_cache`; UI-кнопки «Обновить 3D-плеер»/«Сбросить кэш сайта»; preflight (непусто, ≤262144 B, UTF-8, нет php-тега, nowdoc-пары), успех только при `Content-Type: json` + `ok` + `sha256_after == local`; state `player {id,sha256_after,bytes,at}`.
- **Проверки 21.12.2026:** py_compile OK, `--help` показывает новые флаги; №1: 415 строк, `<?php`=0, `?>`=0, скобки 71/71 (стриппер с учётом строк/комментариев); №2: 567 строк, nowdoc 3/3, скобки 152/152. PHP CLI на машине нет — синтаксис окончательно проверится при вклейке в Code Snippets.
- **Открытый факт (раунд 4):** серверный HTML отзывов — чистый UTF-8 (`byte_test.py`: cp1251-иглы нет, D0–D1 байты), но CDP-скриншот показывал mojibake в мелких runs; рабочая гипотеза — cp1251-литералы внутри JS-бандла. Не закрыто.
- **Граница:** POST на боевой сайт — только по прямому слову владельца; до этого `push_player` не запускать. Имя/id сниппета №2 на сайте задаются в конфиге или флагами.

## 11. V5: лог 7 дней, health, умный поиск, перезапуск пульта (21.12.2026, слово владельца; по локальным бэкапам)

- **Лог:** `log_line` пишет суточные `logs\log_3d_site_<дата>.log` (в папке скрипта, env `STEKLO3D_LOG_DIR` переопределяет), авто-удаляет файлы старше 7 дней. Вкладка пульта «Лог и Диагностика»: последние 25 строк + здоровье + бэкапы.
- **Здоровье сайта:** PHP `?steklo3d_api=health` (POST, тот же токен) → `{server_time, resp_ms, php, wp, mysql, disk_free_mb, disk_total_mb, snippets_table}`; нога `GET /api/health` объединяет PHP-ответ + локальную валидность последних бэкапов (`gzip CRC`, `zipfile.testzip`) + хвост лога. ФАКТ: путь работает только после разклейки сниппета №1 на сайте (id=9) — пока на сайте старый код, нога честно сообщает «нет JSON-ответа».
- **Умный поиск товара (`sync`):** статусы `publish|draft|pending|private` (черновики включены); приоритет: meta `catalog_number` → точный title → slug → title-содержит-шифр → title-содержит-обозначение (`^\d{2}-\d{4}`). Ответ 201 дополнен: `post_title`, `post_status`, `match_method`, `edit_url`, `permalink`, `replaced_old_attachment_id`.
- **Факт по дампу бэкапа 21.12.2026:** prefix таблиц `ms_` (не `wp_`); ACF `catalog_number` нигде не заполнен — шифр живёт только в `post_title`/slug; карточка 646 (publish, 2020) и черновик 3483 (`_dp_original`=646) — оба без meta `catalog_number`; `model_3d_s3d` у 3483 = 3487 (вложения 3487 в `ms_posts` нет — висячая ссылка), фактическое .s3d-вложение = пост 3488 (родитель 3483).
- **Перезапуск пульта (`POST /api/restart`):** родитель spawns detached-дочерний (DETACHED_PROCESS+CREATE_NEW_PROCESS_GROUP), отвечает JSON, `self.wfile.flush()` затем `os._exit(0)`; дочерний биндит порт с ретраями (10×1 с). Грабли: у detached-процесса stdout/stderr невалидны — исключение в handler роняет соединение без ответа, вывод дочернего надо перенаправлять в файл (`logs\restart_child.log`); страница JS переподключается через 2 с (`setTimeout location.reload`). Эталон 21.12.2026: restart → `{"ok":true,"reconnect_ms":2000}` → через 4 с `GET /api/health` отвечает с нового PID.
- **Вёрстка отзывов (плывёт): диагностика по теме `maksimsov`** — `.reviews-item` фиксирован 134px (125 mobile), flex-wrap+justify-content:center; глобальный `hyphens:none` (style.css:164–166) + отсутствие `overflow-wrap` → длинные шифры (`DF-401-002`) не переносятся и растягивают колонку; Autoptimize 3.1.18: html+js+css on, `css_defer=on`, `css_include_inline=on` → первый кадр без стилей (FOUSC-скачок). Предложенный точечный фикс (отдельный шаг): `.reviews-items .reviews-item .text a { overflow-wrap: anywhere; }` + scoped `hyphens:auto`; в Autoptimize `css_exclude` дополнить `css/responsive.css` (или снять `css_defer`) — применить только по слову владельца.

## 12. Факты 21.12.2026 (V5-эксплуатация, пульт, бисекция sync-500)
- Конфиг-ключи ноги: `player_snippet_id`, `player_snippet_name`, новый `player_snippet_file` (файл для push_player; без него — эталонный плеер). Для самообновления моста: `"player_snippet_id": 9, "player_snippet_file": "WP_СНИППЕТ_API_МОСТ.php"`. ФАКТ push id=9: ok, 21238 B, sha256 6f1f642d…, route admin-post 200.
- Грабель ноги (исправлено): в `send()` при обоих не-JSON маршрутах `UnboundLocalError: note` (строка возврата `last` ругалась на `note`) → рваное соединение пульта; фикс: `note = ""` в начале + лог/возврат по `last`. ФАКТ: после правки .py пульт обязан быть перезапущен (`POST /api/restart`) — живой процесс держит старый код.
- ФАКТ health живой сайт (21.12.2026 после клейки id=9): PHP 8.3.38 / WP 7.2 / MySQL 5.7.21, disk_free 215862 МБ, snippets_table true. `POST /api/clear_cache` — ok.
- Бисекция sync-500 (FAKT): guard-маршруты отвечают JSON (без файла → 400 `file`; несуществующий шифр → 404 `product`) → приёмник+умный поиск живы; 500 = wp_die HTML (front 2767 B / admin-post 3097 B) возникает в media-сегменте (`media_handle_sideload` → метаданные/`update_field`). Кандидаты: хуки qTranslate-XT 3.16.1, Permalink Manager Pro, генерация миниатюр плагинов на `wp_insert_attachment`. Фикс — только по слову владельца (try/catch+лог ИЛИ ручное `wp_insert_attachment` без `wp_generate_attachment_metadata`).
- Аудит-цифры бэкапа 21.12.2026 (prefix `ms_`): products 301 (298 publish, 2 draft, 1 private); каталожный `catalog_number` заполнен 0/301; пары дубли-титулов 2 (646+3483, 1250+1788); `_dp_original` 197 строк/185 товаров; все товары с `_thumbnail_id`; висячая `model_3d_s3d` 1 (3483→3487); пустые `yoast_title` 186/301; `single-products.php` без h1; меню-URL `/news` ×2 битый (нет slug news); мусор uploads 1,467 ГБ: wc-logs×7, wio_backup/index.php, 19 дублей PDF ~46,3 МБ, 1485 авторазмерных PNG ~89,3 МБ; в теме 1 живой `console.log` (scripts.js:380).
- Предложение (правило №9): в `CORE\SKILL_core_grabli_general.md` — «после правки кода пульта перезапускать процесс: живой сервер держит старый код; при 2 промахах одного шага POST фиксировать маршрут и бисектировать обработчик guard-пробами (400/404 JSON) до media-сегмента».
- ФАКТ 21.12.2026 (push_player, расширение): обработчик поддерживает создание сниппета (INSERT `ms_snippets` при отсутствии: name/description/code/tags/scope='front-end'/priority=10/active=1, ответ 201 `created`); в ноге — `file_path`-перекрытие и флаг `--push-css-fix` (имя и файл только из конфига — кириллица в аргументах консоли запрещена).
- **Грабель (инцидент 21.12.2026):** `push_player` брал `pid` из конфига (`player_snippet_id: 9`) даже при push по имени → CSS-мини-сниппет перезаписал мост id=9, маршруты умерли. Закрыто: при явном `file_path` конфиг-`player_snippet_id` игнорируется (`pid = player_id or 0`). Урок: перед push по имени — pid обязан быть 0.

## 13. V6, 22.12.2026 (publish-приоритет, `--product-id`, защита `.s3d`, живая приёмка) — слово владельца
- **Приоритет publish > draft:** в `steklo3d_sync_handle` явный `product_id` важнее поиска; при поиске по шифру сначала матчи publish, только потом draft/pending/private. ФАКТ 22.12: `--code DF-401-002 --product-id 646` → 201 `match_method: explicit_product_id`, attachment 3490 в publish-карточку 646 (дубли-титулы 646+3483 без этого правила всегда решались в 3483 — `get_posts` post_date DESC).
- **CLI:** новый флаг `--product-id` (поле `product_id` в multipart `send()` только если nonzero); новый флаг `--push-visual` — push визуального плеера по имени `PLAYER_PATH.stem` с `allow_create=False` (не плодит дубль-сниппет; имя в кириллице держится в коде файла, не в аргументах консоли).
- **Защита `.s3d` от прямого скачивания:** `uploads/.htaccess` `<FilesMatch "\.s3d$"> Require all denied` (guard на `init` — только дописывает, не перезаписывает чужой .htaccess); выдача файла — только GET-маршрут `?steklo3d_api=s3d`: HMAC-SHA256(`post_id|exp`) с секретом `STEKLO3D_SYNC_TOKEN`, `exp` не старше 60 с и не далее 120 с, `HTTP_REFERER`-хост обязан `steklosfera33.ru`. ФАКТ 22.12: прямой GET — 403, маршрут без токена — 403, свежий токен — 200 (125143 B).
- **Токен обязан добываться живо, не при рендере страницы:** WP Super Cache кэширует встроенный токен → на живой странице fetch ловит `token_window` 403 (ФАКТ 22.12). Решение: плеер держит `data-3d-post` (без URL), JS при открытии fetch-ом просит `?steklo3d_api=s3d_token` — handler ставит `DONOTCACHEPAGE`/`DONOTCACHEOBJECT` + `Cache-Control: no-store`; проверено двумя calls — `exp` разный, `X-Super-Cache` пустой.
- **Приёмка живой ноги обязательна (слово владельца 22.12):** нога сама проверяет живым браузером (headless Chrome + CDP), а не владелец: кнопка внутри карточки, РЕАЛЬНЫЙ клик `Input.dispatchMouseEvent`, открылся WebGL-плеер (не Fancybox), canvas ненулевой и отрисовал модель, ползунок разнесения меняет кадр. Для `readPixels` в headless обязателен `preserveDrawingBuffer: true` — без него читается ноль и «отрисовка» выглядит ложно (поправка в плеере 22.12). Ползунок/кнопку ниже вьюпорта надо `scrollIntoView` перед `Input.dispatchMouseEvent`.
- **Приёмка 22.12 (ФАКТ):** кнопка «3D-модель» в `.product-action-btns` рядом с «Запросить стоимость»; клик → open, canvas 454×380, «6722 верш., 13162 граней · инстр. 20», checksum кадра 868055984 → после ползунка 100% 35189 перерисовано → реальный drag мыши изменил кадр снова.

## 14. V7, 22.12.2026 — штатная разведка `--probe-site` + `?steklo3d_api=inspect_wp` (слово владельца)

- `catalog_3d_sync.py`: `--probe-site [--post-id 646]` — headless Chrome CDP (порт 9333: живой переиспользуется, иначе запуск `--headless=new --remote-debugging-port=9333 --user-data-dir=HERE\chrome_probe`), замер: hover-цепочка подменю (retries, `display:block`), `.reviews-items` (slick-класс, justify, ширина), структура `.product-action-btns` + реальный клик `3D-модель` (до/после координаты), селектор состояния. Структурированный отчёт — `logs\probe_*.json` + `log_line`. Пульт: `POST /api/probe_site {"post_id":N}` + кнопка «Разведка сайта». Закон №1 (разведка → варианты → одобрение → правка) — в `Prog\SKILL_prog_steklosfera33_site.md` §0.
- Мост id=9: маршрут `?steklo3d_api=inspect_wp` (POST, тот же токен) → `{ok, snippets:[{id,name,scope,priority,active,modified,code_bytes,sha256}], options, theme}` + `admin_post_..._steklo3d_inspect_wp`. ФАКТ: сниппеты на сайте 1..11, активные — 9, 10, 11; `options` пуст (настройки AO/WSC не читались в этой выдаче — опции сериализованы, flat только скаляры).
- Грабель 22.12.2026: `document.styleSheets[i].cssRules` — CSSRuleList, `forEach` не работает (нужен индексный цикл); `Runtime.evaluate` — следить за балансом скобок в однострочных IIFE; замер «до/после» только после `scrollIntoView` (первый прогон дал `button_delta_px=656` и клик мимо из-за старых координат); после правки `.py` пульт держит старый код — `POST /api/restart` перед проверкой через пульт.
- Приёмка post=646 (обоими путями, CLI и пульт): `button_delta_px=0`, `selector_selected=KATALOG`, `viewer_in_product_info=true`, `menu_gapY=0`/`gapX=0`, `reviews_slick=false` (Slick на живой выдаче отсутствует — факт, не ошибка: блок отзывов — статичный flex с `justify-content:center`).
