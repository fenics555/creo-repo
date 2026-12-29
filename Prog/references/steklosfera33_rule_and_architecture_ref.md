# SKILL_prog_steklosfera33_site (reference)

> Нарезка F-3 (проход 4, 27.12.2026): main [SKILL_prog_steklosfera33_site.md](../SKILL_prog_steklosfera33_site.md) — оглавление и якоря; сюда перенесено дословно: §0–§3.

Факты проверены по дампу 2026-12-21 и живому сайту. Указатель на транспорт: `Prog\SKILL_prog_wp_3d_bridge.md` (мост/приёмник/пульт).

## 0. ПРАВИЛО №1 — закон владельца (22.12.2026)

**СНАЧАЛА РАЗВЕДКА (штатными инструментами моста с записью в лог) → ВАРИАНТЫ ПРАВКИ → ОДОБРЕНИЕ ВЛАДЕЛЬЦА → ПРАВКА.**

Штатный инструмент разведки (одноразовые скрипты в `tmp\` не писать): `catalog_3d_sync.py --probe-site [--post-id 646]` — headless Chrome CDP (1440×900, живой DOM: hover-подменю `.menu`, карусель `.reviews-items`, строка `.product-action-btns` до/после клика) + инспекция сниппетов/настроек WP через API-мост `?steklo3d_api=inspect_wp`. Структурированный отчёт — в `000_АВТОМАТИЗАЦИЯ\logs\probe_<ДДММГГГГ_ЧЧМСС>.json`; пульт: `POST /api/probe_site {"post_id":N}` + кнопка «Разведка сайта». Контрольные проверки отчёта: `button_delta_px` (кнопка `3D-модель` до и после клика — 0 px, плеер вне flex-строки), `selector_is_katalog`, `viewer_in_product_info`, `menu_gapY` (зазор подменю), `reviews_slick`. Замер до/после — строго после `scrollIntoView` (иначе дельта от прокрутки — грабель 22.12.2026).

## 1. Архитектура

- WordPress 7.2, PHP 8.3.38, MySQL 5.7.21, префикс таблиц `ms_`.
- Тема: `maksimsov`; Autoptimize 3.1.18; WP Super Cache.
- Хостинг Beget: анти-бот — без cookie запросы к `/wp-admin/*` дают JS-челлендж; с `Cookie: beget=begetok` + UA Mozilla запрос проходит. Анонимный REST `/wp-json/` = 404.
- Активные плагины (33): ACF free + pro, qTranslate-XT 3.16.1 (мультиязык через маркеры `[:ru]...[:en]` прямо в `post_title`), WooCommerce, duplicate-post, code-snippets, Google Site Kit, Yoast (таблицы `ms_yoast_*`), Permalink Manager Pro, Relevanssi, cyr2lat, classic-editor, disable-comments.
- ФАКТ 28.12: пункты меню — в `ms_posts.post_title` (маркеры `[:ru]…[:]`) и `ms_terms.name` + таблица `qtranslate_term_name` (доказательство: `tmp\log\urn\kilo\peek\menu_detail.json`). Фикс меню F' — CSS-сниппет `WP_СНИППЕТ_CSS_ФИКС.php` id=11 (`display:none !important`, `#wrapper overflow-x: clip`), применён, motion-тест PASS.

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