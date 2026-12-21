---
name: prog_steklosfera33_site
system: Prog
description: Use when: сайт steklosfera33.ru — фактическая архитектура WordPress (PHP/MySQL/префикс ms_/тема maksimsov/Autoptimize), карточки products и шифры, проблемы вёрстки и FOUSC, SEO/мусор, правила безопасных правок через пульт 8770.
when: steklosfera33, WordPress, тема maksimsov, Autoptimize, FOUSC, CPT products, post_title, qTranslate-XT, ACF, yoast, вёрстка, перенос текста, мусор uploads, пульт 8770
priority: high
date: 21.12.2026
executor: Kilo
---

# SKILL_prog_steklosfera33_site — фактическая карта сайта steklosfera33.ru

Факты проверены по дампу 2026-12-21 и живому сайту. Указатель на транспорт: `Prog\SKILL_prog_wp_3d_bridge.md` (мост/приёмник/пульт).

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
