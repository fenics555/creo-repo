# SKILL_prog_steklosfera33_site (reference)

> Нарезка F-3 (проход 4, 27.12.2026): main [SKILL_prog_steklosfera33_site.md](../SKILL_prog_steklosfera33_site.md) — оглавление и якоря; сюда перенесено дословно: §7–§13.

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