---
name: prog_steklosfera33_site
system: Prog
description: Use when: сайт steklosfera33.ru — фактическая архитектура WordPress (PHP/MySQL/префикс ms_/тема maksimsov/Autoptimize), карточки products и шифры, проблемы вёрстки и FOUSC, SEO/мусор, правила безопасных правок через пульт 8770.
when: steklosfera33, WordPress, тема maksimsov, Autoptimize, FOUSC, CPT products, post_title, qTranslate-XT, ACF, yoast, вёрстка, перенос текста, мусор uploads, пульт 8770
priority: high
date: 22.12.2026
executor: Kilo
---

# SKILL_prog_steklosfera33_site — фактическая карта сайта steklosfera33.ru

Факты проверены по дампу 2026-12-21 и живому сайту. Указатель на транспорт: `Prog\SKILL_prog_wp_3d_bridge.md` (мост/приёмник/пульт).

## 0. ПРАВИЛО №1 — закон владельца (22.12.2026)

**СНАЧАЛА РАЗВЕДКА (штатными инструментами моста с записью в лог) → ВАРИАНТЫ ПРАВКИ → ОДОБРЕНИЕ ВЛАДЕЛЬЦА → ПРАВКА.**

Штатный инструмент разведки (одноразовые скрипты в `tmp\` не писать): `catalog_3d_sync.py --probe-site [--post-id 646]` — headless Chrome CDP (1440×900, живой DOM: hover-подменю `.menu`, карусель `.reviews-items`, строка `.product-action-btns` до/после клика) + инспекция сниппетов/настроек WP через API-мост `?steklo3d_api=inspect_wp`. Структурированный отчёт — в `000_АВТОМАТИЗАЦИЯ\logs\probe_<ДДММГГГГ_ЧЧМСС>.json`; пульт: `POST /api/probe_site {"post_id":N}` + кнопка «Разведка сайта». Контрольные проверки отчёта: `button_delta_px` (кнопка `3D-модель` до и после клика — 0 px, плеер вне flex-строки), `selector_is_katalog`, `viewer_in_product_info`, `menu_gapY` (зазор подменю), `reviews_slick`. Замер до/после — строго после `scrollIntoView` (иначе дельта от прокрутки — грабель 22.12.2026).

## 1. Архитектура

- WordPress 7.2, PHP 8.3.38, MySQL 5.7.21, префикс таблиц `ms_`.
- Тема: `maksimsov`; Autoptimize 3.1.18; WP Super Cache.
- Хостинг Beget: анти-бот — без cookie запросы к `/wp-admin/*` дают JS-челлендж; с `Cookie: beget=begetok` + UA Mozilla запрос проходит. Анонимный REST `/wp-json/` = 404.
- Активные плагины (33): ACF free + pro, qTranslate-XT 3.16.1 (мультиязык через маркеры `[:ru]...[:en]` прямо в `post_title`), WooCommerce, duplicate-post, code-snippets, Google Site Kit, Yoast (таблицы `ms_yoast_*`), Permalink Manager Pro, Relevanssi, cyr2lat, classic-editor, disable-comments.

## 2. Карточки products (CPT `products`)

- Всего 301: 298 publish, 2 draft, 1 private.
- Шифр живёт только в `post_title`/slug; ACF-поле `catalog_number` заполнено 0/301.
- ACF-поля карточек: `products_single_*` (title / images / tabs: description, use, characteristics).
- Заголовок карточки — `products_single_title`: заполнен 29/301, фолбэк на `post_title`.
- 3D-модель: attachment + мета `model_3d_s3d` (ACF field key `field_6b23c0514c8ba`, мета-ссылка `_model_3d_s3d`).
- Старые карточки 2020 года (publish) vs черновики duplicate-post (`_dp_original` — 197 строк / 185 товаров).
- Реальные дубли-пары титулов: 646+3483 (DF-401-002), 1250+1788 (ПКБСТ-400).
- Все товары имеют `_thumbnail_id`.

## 3. Пилот 21.12.2026 (ФАКТ)

- POST sync DF-401-002 → 201, product_id 3483 (draft), attachment 3489 (заменил висячий 3487), файл `uploads/2026/12/df-401-002-12.s3d`.
- Media-сегмент сниппета №1 переписан на прямой конвейер: `wp_upload_dir` + `wp_unique_filename` + `move_uploaded_file` + `wp_insert_attachment` (БЕЗ `wp_generate_attachment_metadata` для 3D-бинарников — это был источник 500/wp_die) + `update_post_meta` `model_3d_s3d` и `_model_3d_s3d`; весь блок в try/catch с JSON-ответом.
- Push через пульт 8770 (`--push-player`, sha256-сверка), `clear_cache` (Autoptimize + WP Super Cache).

## 4. Найденные проблемы вёрстки (субагент-аудит темы maksimsov)

- Во всей теме перенос текста есть только в `.nowrap` (style.css:159–168, используется лишь для телефона) → длинные шифры растягивают flex-элементы (`min-width:auto` = min-content при фикс. width):
  - `.reviews-item` 134px (style.css:2139), mobile 125px (responsive.css:796);
  - `.products-item` 290px (style.css:2938), mobile 245px (responsive.css:488);
  - фикс. дропдауны 240/290/150px (style.css:596/717/732) с `left:240px/290px`.
- Шапка: `#header` height 84px fixed + `.container` 1190px.
- `#promo` — абсолютные заголовки без max-width (style.css:1099–1122).
- `.products-categories` отрицательные поля −125px привязаны к 1190px, но container на ≤1199px = 690px.
- Невалидный `text-align: red` (style.css:182).
- FOUSC-первый кадр: `css_defer=on`, `css_include_inline=on`, `js_defer_inline=on`, css_exclude НЕ содержит `css/style.css` и `css/responsive.css` → первый кадр без стилей.
- Предложенный безопасный CSS-патч (min-width:0 для flex-детей, scoped `overflow-wrap:anywhere` + `hyphens:auto`, max-width для абсолютных заголовков) — **НА УТВЕРЖДЕНИЕ ВЛАДЕЛЬЦА**, не применять без отдельного слова.

## 5. SEO / мусор

- Пустые `yoast_title`: 186/301.
- `single-products.php` без h1 (h1 только в archive-шаблонах).
- Битое меню `/news` ×2: нет slug news; CPT news отсутствует, тема использует post.
- Мусор uploads 1,467 ГБ: `wc-logs/*.log` ×7, `wio_backup/index.php`, 19 дублей PDF ~46,3 МБ, 1485 авторазмерных PNG ~89,3 МБ.

## 6. Правила безопасных правок

- Боевой сайт — только через пульт 8770 / приёмник сниппета №1 и только по прямому слову владельца.
- CSS-патч темы и настройки Autoptimize — только по отдельному слову владельца.
- Эксперименты — только на копиях (оригиналы Z: не трогать).
- Проверка sha256 после push.
- Живой пульт держит старый код — после правки `.py` обязателен `POST /api/restart`.
- Бэкапы строго через приёмник (`X-Steklo-Sha256` + gzip CRC / zip test).

## 7. Факты 21.12.2026 (CSS-фикс, инцидент с id=9, кэш)

- Мини-сниппет `WP_СНИППЕТ_CSS_ФИКС.php` (Z:\...\000_АВТОМАТИЗАЦИЯ\): аддитивный CSS через `wp_head` (`<style data-noptimize="1">`, nowdoc `<<<'CSS'`) + AO-исключение темы; отключается галочкой в Code Snippets. Факт: патч присутствует в динамической выдаче (проверено min-образцами `min-width:0`, `overflow-wrap:anywhere` на `?cb=` URL).
- **Грабель AO:** исключение CSS — фильтр `autoptimize_exclude_css` (не `autoptimize_css_exclude`); в файле исправлено, но динамическая выдача ещё показывала агрегат → применяется только после перестройки AO-кэша.
- **Инцидент (ФАКТ):** при push мини-сниппета нога подставила `snippet_id` из конфига (`player_snippet_id: 9`) вместо поиска по имени → CSS-код перезаписал сниппет **id=9** (мост). Все маршруты мёртвы (health отвечает HTML страницы). Восстановление — только действием владельца: в Code Snippets UI вернуть код `WP_СНИППЕТ_API_МОСТ.php` в сниппет id=9 (бэкап прежнего кода есть в опции `steklo3d_snippet_backup_9`), CSS-фикс оформить отдельным сниппетом; затем `--push-css-fix` и `clear_cache`.
- **Грабель (закрыта в коде ноги):** `push_player()` теперь игнорирует `player_snippet_id` при явном `file_path` (кириллица в аргументах консоли не используется — имя/файл берутся из конфига, флаг `--push-css-fix`); обработчик мостa поддерживает создание сниппета (INSERT при отсутствии) — но пока сам мост не восстановлен, push невозможен.
- WSC/fastcgi отдаёт статический кэш: скриншоты «после» байт-в-байт равны «до» (headless Chrome получил кэш), каталог без JS рендерит только заглушку «JavaScript required, cat_id=-8307». Визуальная проверка блокировки растяжения — только после сброса WSC/AO и рендера с JS.
- Скриншоты до/после: `D:\AI\tmp\shots\` (удалять по завершении проверки).

## 8. ФАКТ 21.12.2026 (CSS-фикс отдельным сниппетом id=11 + проверка вёрстки)

- Пульт 8770 жив (PID 24240), `GET /api/health` = 200 JSON: PHP 8.3.38 / WP 7.2 / MySQL 5.7.21, `snippets_table: true` → сниппет №1 (id=9) восстановлен (health отвечает только через него).
- `--push-css-fix` → `{"ok":true,"id":11,"bytes":2391,"status":201}`, `sha256_after 29c0757e…` — создан ОТДЕЛЬНЫЙ сниппет, id=9 не затронут. Грабель подтверждена в коде: при явном `file_path` `pid=0` → поиск по имени + INSERT (`catalog_3d_sync.py:181`, `646–650`).
- `POST /api/clear_cache` через пульт требует JSON-тела: без тела — «ничего не отправлено»; с `{}` + `Content-Type: application/json` → `{"ok":true,"cleared":{"autoptimize":true,"wpsc":true}}`.
- Замер через CDP headless Chrome (stdlib websocket, `D:\AI\tmp\site_verify\verify2.py`), вьюпорт 1440: `#header` 1425×84, `.container` 1190, `#header .menu ul` overflow 0; `.reviews-item` = 134px и `.products-item` = 290px, overflow 0 → растяжение устранено, `min-width:0` применяется (computed `0px`), `style[data-noptimize=1]` = 1.
- FOUSC: первый кадр со стилями — AO-агрегат inline `<style media="all">` (offset 1213) + патч `data-noptimize` (offset 129079). Факт: `autoptimize_exclude_css` темы в агрегат не добавляет (`link[rel=stylesheet][href*="maksimsov/css"]` = 0, правила темы остаются в inline-агрегате) → FOUSC снимается inline-агрегатом, исключение проявится только после перестройки AO-кэша.
- Грабель скриншотов: `--screenshot` в headless снимает только вьюпорт; full-page — только `Page.captureScreenshot{captureBeyondViewport:true}`; для crop обязателен и `clip`, и `captureBeyondViewport` (иначе пустой кадр). Скриншоты удалены по завершении (слово владельца).
- Остаток, не покрытый патчем: на каталоге `.products-categories` = 1440px > container 1190 (отрицательные поля −125px) — отдельная проблема, править только по слову владельца.

## 9. ФАКТ 21.12.2026 (десктоп-выравнивание .products-categories, остаток закрыт)

- В `WP_СНИППЕТ_CSS_ФИКС.php` добавлен блок `@media (min-width: 1200px) { .products-categories { max-width: 1190px; margin-left: auto; margin-right: auto; } }` — перекрывает `margin-left/right: calc(((1440px - 1190px)/2) * (-1))` = −125px из `style.css`; mobile-поля −25px из `responsive.css` не тронуты.
- Push по имени → `{"ok":true,"id":11,"status":200,"bytes":2704,"sha256_after":"05b91c218735fa2a…2f1b24a4"}` — ОБНОВЛЕНИЕ существующего сниппета (не новый); `POST /api/clear_cache` → `cleared {autoptimize: true, wpsc: true}`. Бэкап прежнего кода — штатно на сайте: `wp_options steklo3d_snippet_backup_{id}` создаётся ДО `$wpdb->update`, локальная копия с шара не нужна.
- Замер после (headless Chrome + CDP, вьюпорт 1440): `.products-categories` = **1190px**, `margin-left/right = 0px`, `x = 125` — совпадает с `.container` (`w=1190, x=125`), блок стоит по контейнеру.
- Грабель удаления tmp-папки: `Remove-Item` не работал, пока жив headless-Chrome держал `lockfile`/`WebStorage`/`Sync Data`; снял адресно по `CommandLine` (`Get-CimInstance Win32_Process`, основной PID 29420 + дети), не по имени процесса (§4.5). Профиль CDP (`profile_cdp*`) живёт внутри tmp-папки — удаляется вместе с ней.
- Крах зафиксирован: `crash\SKILL_crash_bash-zshare_result_word_crash.md` (ПОВТОРЫ 1) — консольный вызов с `Z:` вернул служебную строку вместо вывода; в `INBOX.md` была `[VIEW] ЗАЩИТА IDLE` (не КРАХ).

## 10. ФАКТ 22.12.2026 (фикс. размер `.reviews-item` + конфликт разрешения post 646)

- По прямому слову владельца `.reviews-item` выведена из общего блока A (`min-width:0`); вместо него `flex: 0 0 134px; width: 134px; max-width: 134px;`; мобильный блок `@media (max-width: 499px)` — `125px` (брейкпоинт 499px — из живого `responsive.css`, блок с `width:125px` для `.reviews-item`).
- Push по имени → `{"ok":true,"id":11,"status":200,"bytes":3172,"sha256_after":"8f6c408a…"}` — ОБНОВЛЕНИЕ существующего сниппета; `POST /api/clear_cache` через пульт 8770 → `cleared {autoptimize: true, wpsc: true}`. Бэкап до правки: `D:\AI\tmp\backup\WP_CSS_FIX_bak.php` (файл на Z: без BOM, проверка якорей `Select-String`).
- CDP-замер живого сайта (headless, viewport 1440, после сброса кэса): `.reviews-item` computed = 134px, `overflow: 0`, один ряд (на главной `count=1` — отрендерена одна карточка; карточка стоит ровно 134px, текст переносится, полоски нет).
- Конфликт разрешения (ФАКТ): пока существует draft-дубль 3483, маршрут sync по `code` всегда выбирает его — `get_posts` (post_date DESC) даёт newer-first, `title_exact` не проходит из-за qTranslate-маркеров в `post_title`, выигрывает `title_contains_code`. Прямая загрузка в published post=646 существующими маршрутами невозможна: нужно слово владельца — удалить draft 3483 (тогда `--code DF-401-002` попадёт ровно в 646) или добавить поддержку `post_id` в `steklo3d_sync_handle`. Доказательства: дамп 21.12 (`ms_posts`: 646 publish / 3483 draft, одинаковые титулы), ответ пилота `product_id 3483`.
- На странице 646 `.steklo3d-btn` отсутствует (плеер печатает кнопку только при выставленном `model_3d_s3d`); два найденных DOM-хита «3D Модель» — узлы темы, не кнопки плеера.
- Грабель CDP: клиентский кадр websocket обязан быть замаскирован (RFC-6455) и заголовок кадра читается 2 байтами; full-page скрин — только `captureBeyondViewport` + `clip`. Heredoc (`<<'EOF'`) в PowerShell 5.1 не поддерживается — скрипт писать файлом `.py`.
- Контрольные скриншоты сняты и удалены по слову владельца (`D:\AI\tmp\shots\`).

## 11. ФАКТ 22.12.2026 (post 646, кнопка в карточке, защита `.s3d`, живая приёмка кликом)

- Модель `DF-401-002.s3d` загружена в publish-карточку **646** (`--code DF-401-002 --product-id 646`, `match_method: explicit_product_id`, attachment 3490, `uploads/2026/12/df-401-002-13.s3d`); draft-дубль 3483 остаётся с прежним вложением 3489 (не трогали).
- Сниппет плеера — id=10 (`--push-visual`, поиск по имени без создания). Кнопка переименована в «3D-модель» и через JS `placeWrap` встраивается в `.product-wrapper .product-action-btns` — ФАКТ: ряд с «Запросить стоимость», не шапка.
- Защита от скачивания: `uploads/.htaccess` (FilesMatch `\.s3d$` — deny), выдача только по одноразовому HMAC-токену 60 с + реферер-домен; ФАКТы: прямой `.s3d` = 403, маршрут без токена = 403, свежий токен = 200. Токен запрашивается JS живо (`s3d_token`, `DONOTCACHEPAGE`), т.к. WSC кэширует встроенные токены (инцидент `token_window` 403 на живой странице).
- Живая приёмка ноги (headless Chrome + CDP, клик `Input.dispatchMouseEvent`): плеер открылся (не Fancybox), canvas 454×380, «6722 верш., 13162 граней · инстр. 20», checksum кадра до=868055984, после ползунка=35189 пикселей перерисовано (checksum изменился), реальный drag ползунка мышью — кадр изменился снова. Для `readPixels` в headless добавлен `preserveDrawingBuffer: true`.
- Скриншот открытого плеера снят для визуального контроля и удалён по слову владельца.

## 12. ФАКТ 22.12.2026 (закон №1, `--probe-site`, клининг CSS-фикса, вынос плеера, KATALOG)

- Правило №1 закреплено выше; штатная разведка: `--probe-site` + `?steklo3d_api=inspect_wp` (мост id=9), отчёты `Z:\...\000_АВТОМАТИЗАЦИЯ\logs\probe_*.json`.
- `WP_СНИППЕТ_CSS_ФИКС.php` (id=11) очищен по скриншотам: убраны `#header`/`.menu` (`min-width:0` и `max-width:calc(100% - 15px)` на дропдаунах) и фиксированная ширина `.reviews-item`; оставлен только мягкий `.reviews-item .text { overflow-wrap: break-word; }` без изменения ширины слайда. Атрибуция зазора зондом (headless): `min-width:0` + `max-width:calc(100% - 15px)` сжимали 2-ю колонку 240→160 px при `left:240px` 3-го уровня → зазор 80 px; тема без этих правил примыкает вплотную (`left:240` = 240, `left:290` = 290, gap 0).
- Плеер id=10: в `.product-action-btns` только кнопка `.steklo3d-btn`; блок `.steklo3d-viewer` переносится `placeWrap` в `.product-info` под `.product-actions` — полноширинный, рамка, `✕ Закрыть` (`data-act="close"`). `KATALOG` по умолчанию (без учёта регистра, иначе первое состояние) — во всех 3 вьюверах.
- Приёмка `--probe-site` post=646 (1440×900): `button_delta_px=0`, `selector_selected=KATALOG`, `viewer_in_product_info=true`, `menu_gapY=0`/`gapX=0`; на живой выдаче Slick отсутствует (`htmlHasSlick=false`, `scripts.js` — 0 вхождений): блок отзывов — статичный flex `justify-content:center`, 1 элемент 134px (тема style.css:2139) → «сжатый по центру». При загрузке Slick расчёт слайдов больше не перебивается правилом ширины.
- Push: id=11 `170dcebd…` (2621 B), id=9 `b4b54ec3…` (28513 B, маршрут `inspect_wp`), id=10 `9888b4ed…` (33804 B); `POST /api/clear_cache` ok; пульт перезапущен (живой держал старый код) и проверен `POST /api/probe_site`: delta 0, KATALOG.

## 13. ФАКТ 22.12.2026 (Ф1+Ф2+Ф4: ограничитель блока отзывов 1190px, приёмка на 1920×1080)

- Причина растяжения на скриншотах владельца (со слов владельца): широкий экран `1920px+` и/или старый кэш — правило темы `.reviews-items { width: calc(100% + 30px); margin: -15px }` выходит за `.container` на 15 px с каждой стороны. Поставлен жёсткий ограничитель (без `#header`/`.menu`): `.reviews-items, #page.reviews .reviews-items { max-width: 1190px; margin-left: auto; margin-right: auto; }` и `.reviews-title { max-width: 100%; overflow-wrap: break-word; }` — блок `Д` в `WP_СНИППЕТ_CSS_ФИКС.php` (id=11).
- Push по имени → `{"ok":true,"id":11,"status":200,"bytes":3114,"sha256_after":"5f993d16…32ef"}`; `POST /api/clear_cache` → `cleared {autoptimize: true, wpsc: true}`. Бэкап до правки — `D:\AI\backup\Z_3D_2026-12-22\WP_СНИППЕТ_CSS_ФИКС.php.bak` (2621 B, файл на Z: с BOM — проверено, push читает UTF-8).
- Приёмка headless CDP на 1920×1080 (после push+кэш): главная — `.reviews-title` и `.reviews-items` строго `w=1190` (x358–1548, по центру контейнера), `scrollWidth=1905` — горизонтального скролла нет; правила Ф присутствуют в выдаче CSS API. На `/reviews/review1/` в headless-DOM секции `.reviews*` нет (рендер плагином), но правило `#page.reviews .reviews-items` в выдаче активно — при рендере ограничит блок.
- ФАКТ темы: `body { overflow-x: hidden }` в `style.css` — горизонтальный скролл из этого блока темой запрещён; медиа-правила `.reviews*` существуют только для ≤767/≤499, на десктоп-разрешениях работает базовое правило с `calc(100%+30px)`.
- Метод (повтор, подтверждён): приёмка headless через CDP (`Emulation.setDeviceMetricsOverride` 1920×1080), замеры `getBoundingClientRect` + `getComputedStyle` + перечисление правил из `document.styleSheets`; клиентский websocket-кадр маскируется (RFC-6455). Временные probe-файлы `tmp\site_verify\` удалены по слову владельца.

## 14. ФАКТ 22.12.2026 (причина дефекта белой карточки отзыва — баттл 5 раундов с DeepSeek)
- Причина подъёма (замер headless 1920×1080, expA/expB/expC): `<img height="746">` без CSS-height внутри фиксированного `.img` box 176px (`style.css:2143–2156`, `align-items:center`) → переполнение вверх `(746−176)/2 = 285px`; `#reviews` `z-index:95` (`style.css:2088–2094`) рисует поверх блока преимуществ; `margin-top:-30px` (`style.css:2125`) даёт лишь 30px, нахлёст не создаёт; сжатие по ширине — `width:134px` (`style.css:2139`). Slick-часть (по словам советника ~330px в браузере владельца) — не подтверждена: живой факт `htmlHasSlick=false`, блок статичный flex.
- media-правила `.reviews*` — только ≤767/≤499: на 1440×900 и 768×1024 база активна, overflowUp 285 сохраняется (expB); на 375×812 `height:auto` (`responsive.css:798–801`) → бокс становится высотой img (746px), overflowUp=0 — отдельное поведение, фикс его не трогает.
- Согласованный вариант (на одобрение владельца, сайт НЕ менять до одобрения): блок `Д` оставить (только горизонтальный ограничитель 1190; удаление меняет bleed 1220/−15, на вертикаль не влияет), добавить блок `Е` в `WP_СНИППЕТ_CSS_ФИКС.php` (id=11): `@media (min-width:768px){ #reviews .reviews-items .reviews-item .img img { max-width:100%; max-height:176px; width:auto; height:auto; object-fit:contain; } }`.
- Приёмка до одобрения (вне сайта, inject в headless): expC — overflowUp 285→0 на 1920/768, без изменений на 375; визуальная — `tmp\battle\battle_reviews_white_card\shot_e_1920x1080.png`. Протокол баттла: `tmp\battle\battle_reviews_white_card\` (r1–r5_answer.txt, expA/B/C).
- Метод (повтор): мост `chrome_kilo_bridge` — целевая вкладка строго одна, префикс-паспорт, post-factum `content_present` по НОВОМУ sha256; `read` со старым sha256 = доставка не подтверждена. EXT_TIMEOUT ≠ недоставка — проверка post-factum/ответа обязательна.
- Формула приёмочного чеклиста (Раунд 5, sha256=3b84e78d…, одобрена Исполкомом по expC): инварианты на всех 4 разрешениях — `z-index #reviews === 95`, diff computed `#header`/`.menu`/`.products-item`/`.products-item .title`/`.products-categories`/`.breadcrumbs` === 0 против baseline, `nth-child(n+7)` на ≤499 без изменений; в центре иконки преимущества `elementFromPoint` обязан возвращать `.features-item`, не `IMG`. Пороги PASS: `overflowUp === 0` (допуск ±1 px), `img height ≤ 176px` (`max-height:176px`, `object-fit:contain`), item `134px` (mobile `125px`), `.img` `176px` на ≥768, `flex-wrap/justify-content` без изменений; на 375 блок Е не применяется (`matchMedia('(min-width:768px)')` false, `.img height:auto` → бокс 746px). Порог FAIL: `overflowUp > 1px` на ≥768, `img > 176px`, любое изменение защищённого свойства, `z-index !== 95`, `elementFromPoint` → `IMG`.
- Спецификация приёмочного тест-инструмента (Раунд 5): два независимых снимка на разрешение — raw серверный HTML (без JS, stub `htmlLen ~999`, один `.reviews-item`) против live DOM после JS/Autoptimize (CDP headless, networkidle + load, computed + rects + `elementFromPoint`);stub vs real-browser-карточка ~330 px различается по трём признакам: текст «GLASS ТЕХНОЛОГИИ» в `textContent`, computed width `134px` vs `~330px`, источник ширины (inline style / селектор плагина / `responsive.css` / Slick-атрибуты при `htmlHasSlick=false`); выход — JSON per viewport (`mediaMatches`, `reviews{itemsWidth,itemWidth,imgHeight,overflowUp,boxImgHeight,zIndex,flexWrap}`, `featuresHit`, `header`, `menu`, `products`) + PNG full page (`captureBeyondViewport:true`) и клип зоны наложения; финальный PASS только после сверки с живым рендером владельца (headless — необходимое, но недостаточное условие).

## 15. ФАКТ 22.12.2026 (Блок Е применён, штатный `--visual-test` в `catalog_3d_sync.py`, живой прогон PASS)

- Блок Е внесён в `WP_СНИППЕТ_CSS_ФИКС.php` (файл на Z: без BOM, EOL LF — проверено; ранее в памяти числился с BOM — состояние диска свежее), push по pathspec-маркеру: `{"ok":true,"id":11,"bytes":3570,"sha256_after":"20740abe…ad8d"}`; `POST /api/clear_cache` → `cleared {autoptimize:true, wpsc:true}`. Бэкапы: `D:\AI\backup\Z_3D_2026-12-22\` (PHP + .py).
- `--visual-test` (V5.0 моста): CDP flat-сессия (`Target.createTarget`+`attachToTarget flatten:true` — без attach `Runtime.evaluate` даёт -32601), разрешения 1920×1080/1440×900/768×1024; чек-лист §14: `overflowUp≤1`, `img≤176`, `.img` бокс `176` при ≥768, `z-index #reviews==95`, diff computed `#header`/`.menu` против `logs\visual_baseline.json` (первый прогон создаёт baseline), кнопка `3D-модель` на `post=646` (текст + клик + viewer `hidden==false`). Выход: отчёт `logs\visual_report_<ts>.json` + full PNG (`captureBeyondViewport:true`) + clip PNG зоны `#reviews` (в `clip` обязателен `scale` — без него -32602 Invalid parameters).
- `featuresHit` условный: headless-DOM FACT — плагин-блок преимуществ не рендерится (`probeU_realUA.json: hasFeatures=false`; raw HTML без `id="features"`/`class="features-item"`), поэтому проверка срабатывает только если `.features-item` в DOM; иначе `featuresHit_skipped=true` (headless — необходимое, но не достаточное условие по §14).
- Живой прогон (итог `logs\visual_report_20261222_131024.json`, PASS): на всех 3 разрешениях `itemsWidth 1190/1190/720`, `itemWidth 134`, `imgHeight 176`, `overflowUp 0`, `zIndex 95`, `headerDiff {}`, `menuDiff {}`; кнопка `3D-модель` (110×35 px) клик → viewer открыт (`hidden:false`). Скриншоты full+clip — в `000_АВТОМАТИЗАЦИЯ\logs\`.
- Предложение по скиллу (правило №9, уже учтено этим §15): в `SKILL_prog_tool_template.md` для приёмочных CDP-тестеров зафиксировать: flat-attach обязателен перед `Runtime.evaluate`; `clip` требует `scale`; обработка `r.get("error")` в eval-обёртке (иначе `NoneType`-крах); условные проверки для плагино-рендерящихся блоков.

## 16. ФАКТ 22.12.2026 (пульт V5.4, масс-деплой s3d: 404 product; id плеера = 10)
- Пульт `catalog_3d_sync.py` (Z:) обновлён до V5.4: `GET /api/download?code=` (отдаёт `.s3d` вложением, проверено 125143 B, `Content-Disposition`), `POST /api/send_job` + `GET /api/send_job` (фоновая отправка всех с прогрессом `total/done/ok/fail`), UI: карточки статистики (всего/с 3D/на сайте/без 3D), фильтр «Без .s3d», ссылка-скачивание, авто-обновление 10 с, полоса прогресса. `py_compile` OK, `node --check` извлечённого JS OK.
- **Конфиг-баг исправлен:** `site_bridge_config.json` указывал `player_snippet_id=9` и `player_snippet_file=WP_СНИППЕТ_API_МОСТ.php` — кнопка «Обновить 3D-плеер» перезаливала API-мост сам в себя. Верно: **id=10**, файл `WP_СНИППЕТ_3D_ПЛЕЕР.php`; push подтверждён: `{"ok":true,"id":10,"bytes":34079,"sha256_after":"d137e165…0883"}`.
- **Массовая загрузка `.s3d` упирается в отсутствие карточек товаров:** мост ищет пост CPT `products` по шифру (`WP_СНИППЕТ_API_МОСТ.php:125`), и на все коды кроме `DF-401-002` отвечает `404 {"ok":false,"error":"product"}`. Прогон `{"all":true}`: 246 отправок за 219 с, успешных 0; создание товаров в мосте не предусмотрено. Нужен источник карточек (экспорт/создание CPT) до повторного масс-пуша.
- Живой деплой: `push_player` → id 10 OK, `clear_cache` → `{autoptimize:true,wpsc:true}`, `probe_site` post 646 → `button_delta_px=0`, `selector_selected=KATALOG`, `viewer_in_product_info=true`, `menu_gapY=0`, `reviews_slick=false`.
- Рендер-PNG: см. `Creo\API\SKILL_creo_jlink_raster_render.md` §9 (модуль `D:\AI\tools\agent\creo_export`… см. §9 там), GUI-скрытый Creo, градиентный ключинг, пилот DF-401-002).

## 17. ФАКТ 22.12.2026 (product_map и массовая загрузка 244 .s3d; геометрия 1:1)
- **Карта `product_map.json`** (`Z:\...\000_АВТОМАТИЗАЦИЯ\product_map.json`): источник — дамп `backups\2026-12-21\steklo3d_backup_20261221_213228_db.sql.gz` (распакованный `wp_posts`, префикс `ms_`, 2203 строки, **302 product**, 23 колонки; парсер терпит extended INSERT). Сопоставление: `CATALOG_NUMBER`/код папки ↔ `post_title` опубликованного `products`; приоритет — код в заголовке (границы слова, **исключён `p-p-<шифр>`**), затем slug; дубли решаются оценкой title=3 > slug=2. Итог: **244 из 246** с `.s3d` сопоставлены; не сопоставлены `ChM-401-001`, `ChM-401-002` — **в products их нет** (все статусы). Примеры: DF-401-002→646, DF-401-001→360, DF-401-039→2668, KPG-401-001→677, PPl-401-001→731.
- **Пульт** (`catalog_3d_sync.py`): `load_product_map()` читается на каждый запрос; `POST /api/send` и `/api/send_job` передают `product_id` из карты (ответ `... [product_id=NNN]`, поле `mapped`). Мост при `product_id>0` берёт карточку напрямую (`WP_СНИППЕТ_API_МОСТ.php:85-90`), без поиска.
- **Масс-загрузка (живой прогон):** `/api/send_job` — 246 задач, **244 ok / 2 fail (ChM, 404 product)**, 20:11–20:13 (≈2 мин, ~1.5–2 с на файл); `clear_cache` → `{autoptimize:true,wpsc:true}`; приёмка `probe_site`: 646 → `btn_delta=0, sel=KATALOG, in_product_info=True`; 677 (KPG) и 731 (PPl) → `btn_delta=0, in_product_info=True` (селектора состояний нет — S3D2 `states=1`). `sync_state` в пульте: **244 отправлено из 253**.
- **Геометрия картинок сайта (живой CSS темы maksimsov):** галерея `.product-images .product-images-slider-items` — `width:390px;height:390px` (медиа 380), img `width:100%;aspect-ratio:1/1;object-fit:contain` → **1:1, без кропа**; сетка `.products-item` — `width:290px`, `.img{aspect-ratio:1/1}`, img `height:90%;aspect-ratio:1/1;object-fit:cover` → **1:1 с кропом краёв** (нужны поля ≥32 px); миниатюры 120/110 px. Загруженный эталон `23-1017gri-jpeg1/2.png` — **940×940 RGBA, dpi≈1000**; старые картинки сайта не квадратные (`2-21.png` 1600×825, `401.png` 640×381) и режутся `cover` — квадрат 940×940 предпочтителен.

### Решения владельца 22.12.2026 (каталог/карточки, дополняют §17)
- **Все шифры — только из `CATALOG_NUMBER`** (параметр сборки), не из имён папок/файлов.
- **Имена PNG: `<CATALOG_NUMBER>-jpeg1.png`, `-jpeg2.png`, `-jpeg3.png`** (940×940 RGBA, поля ≥36 px).
- `product_map.json` хранится на `Z:\...\000_АВТОМАТИЗАЦИЯ\` (владелец работает удалённо, смена раскладки не нужна).
- Старые имена файлов **специально не переименовывать** — исправлять постепенно в процессе обновления.
- Шаблон карточки можно довести до идеала по уже готовым примерам; при сомнениях — запрашивать проверку по самой сборке.
- Загрузку на сайт допускается делать **готовыми пачками** (Creo медленный): собрали N — отправили N, затем следующая пачка.

## 18. РЕГЛАМЕНТ МОСТА И САЙТА — ПЕРИОДИЧЕСКИЙ ЦИКЛ (слово владельца 22.12.2026)
> Работа ведётся **повторяющимися циклами**; правила живут здесь и обновляются по факту, а не в чате.
1. **Скан узла** (PLM Reader, боевая БД на `Z:`): параметры `CATALOG_NUMBER`, `КАТАЛОЖНОЕ_НАИМЕНОВАНИЕ*`, `CATALOG_NAME*`.
   Нет шифра/имён → позиция в лист «подготовить к каталогу» (аудит: `catalog_params/audit2.py`).
2. **Контроль ревизий**: для каждой позиции брать **максимальную существующую** `<модель>.asm.N`; если модель новее
   заводского PNG — картинка в очередь на перерендер (`catalog_params/revision_gap.py`).
3. **3D**: S3D4 чистым J-Link (`inst` + `vrml` по `base/JPEG/KATALOG/RAZN`) → `<CATALOG_NUMBER>.s3d`; бэкап `*.pre_jlink`;
   состояния обязательны (иначе в плеере нет ползунка «Разнести»); `zero_deltas` = ориентационное состояние, нужен RAZN.
4. **Рендеры PNG**: `<CATALOG_NUMBER>-jpeg1.png` (собранный), `-jpeg2.png` (разнесённый), при необходимости `-jpeg3.png`;
   **940×940 RGBA**, фон `A=0`, поля ≥36 px; источник — текущая ревизия сборки/вид чертежа; старые имена не переименовываем.
5. **Карточки**: `product_map.json` (Z, `000_АВТОМАТИЗАЦИЯ`) из дампа WP (`ms_posts`, `products` publish, код в заголовке);
   `POST /api/send_job` подставляет `product_id`; карточку создаём/обновляем пачками.
6. **Публикация**: `send_job` → `clear_cache` → приёмка `probe_site` (3 карточки разных разделов: кнопка 3D, `KATALOG`, ползунок).
7. **Отчётность**: логи (`jl_s3d4/log.jsonl`, `send_job`), `STATE.md`, этот регламент и скиллы; при сомнении — проверка по самой сборке.
8. **Обновление правил**: любое изменение конвейера сначала фиксируется здесь/в профильном скилле (правило №9), затем код.

## 19. ТОКЕН МОСТА — РОТАЦИЯ И ГИГИЕНА (слово владельца 23.12.2026)
- Токен моста живёт в двух местах: `WP_СНИППЕТ_API_МОСТ.php` (constant `STEKLO3D_SYNC_TOKEN`) и `site_bridge_config.json`.
  **Никогда не печатать его в чат/логи/отчёты; не класть в батники и tmp.**
- **Механизм ротации есть:** `D:\AI\tools\agent\site_token_rotate.py` (dry-run `--dry-run`): бэкап конфига+сниппета →
  новый токен в локальный сниппет → push сниппета **старым** токеном (id 9 `WP_СНИППЕТ_API_МОСТ`) → новый токен в конфиг →
  проверка сайта пультом; при сбое — откат. Журнал без секрета: `D:\AI\tmp\log\security\token_rotate.log`.
- Живая проверка 23.12.2026: push ok (route `/?steklo3d_api=push_player`), сайт ok; **старый токен → 403 `token`**, новый → 405 `method` (значит принят).
- Регламент: ротировать **планово (раз в месяц)** и **сразу после любой передачи файлов наружу** (Google/мессенджеры/архивы),
  а также при подозрении на утечку. После ротации — `probe_site` и `--clear_cache`.
- **Хранение (слово владельца 23.12.2026):** токен вынесен из `site_bridge_config.json` в подпапку на Z:
  `000_АВТОМАТИЗАЦИЯ\secrets\bridge_token.txt` (ACL: только владелец/Администраторы/SYSTEM), в конфиге — `token_file`.
  Пульт (`load_cfg`) читает токен из файла на каждый запрос; запись — атомарная.
- **pythonw:** у скрытого процесса `sys.stderr=None` — пульт сам перенаправляет журнал в `logs\pult_console.log`,
  иначе потоки Handler падают и соединение рвётся (живой случай 23.12.2026).
- Остаётся открытым (аудит P1): авторизация пульта `0.0.0.0:8770`, бэкап конфига при записи, восстановление attachment в PHP-мосте.
- **Расхождение 3D и фото карточки** (DF-401-056): причина — заводской PNG старой ревизии; замер `revision_gap.py` 22.12.2026:
  150 из 253 моделей новее своих `*-jpeg*.png` (95 совпадают), 1 без PNG, 3 без `.asm`. Карточку приводить к текущей ревизии
  перерендером PNG, 3D не «откатывать».


## РЕНДЕРЫ ДЛЯ КАРТОЧЕК — ПРАВИЛА ПУЛЬТА САЙТА (23.12.2026)
- Кадры для сайта: 940×940 RGBA, поля ≥36 px; фон прозрачный (ключинг от границ + срез d≤24).
- Источник: Creo PNG «с настройками» (A2/A0, 600 dpi, 24-bit) — НЕ «PNG-снимок»; API-экспорт пересжимать (compress_level=9), иначе 1.5–1.7 ГБ.
- Имена: <КАТАЛОГ>-jpeg1.png (собранный), -jpeg2.png (разнесённый); старые old-jpeg1/2.png НЕ удалять — они эталон и страховка.
- Приёмка кадра: автосравнение с old-jpeg* (object ±5%, поля ±10 px, gold ±0.3 п.п.), ориентация по правилам compact/axial/plate, флаги END_ON_LONG/PLATE_EDGE_ON/VIEWUP_*.
- Фит кадра: только через именованный вид WEB в Creo GUI; ScreenTransform/Fit-команды в A2 не центрируют (факты в скилле рендера).
- Каталог/модель/папка: раскладка D:\AI\tmp\РЕНДЕРЫ\<группа>\<каталог>\; промежуточные A2/кроп в папке каталога не держать.
