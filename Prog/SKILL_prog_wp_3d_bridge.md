---
name: prog_wp_3d_bridge
system: Prog
description: Use when: «Мост на сайт» steklosfera33.ru — синхронизация каталога и .s3d (S3D4) с WordPress, PHP-сниппет Code Snippets, приёмник по токену, веб-пульт 8770, портативность на шаре Z:.
when: мост на сайт, steklosfera33, WordPress, wp-json, Code Snippets, ACF, model_3d_s3d, catalog_3d_sync, каталожный шифр, BRIDGE_API_TOKEN, X-Steklo-Token, портативный пульт
priority: high
date: 28.12.2026
executor: Kilo
---

## Справочник (references/)

Хроники §7–§20 перенесены дословно в [references/CHRONICLE.md](references/CHRONICLE.md):
§7 [v2-fakty](references/CHRONICLE.md#n-v2-fakty) · §8 [beget-routes](references/CHRONICLE.md#n-beget-routes) · §9 [v3-json-api](references/CHRONICLE.md#n-v3-json-api) · §10 [v4-snippets](references/CHRONICLE.md#n-v4-snippets) · §11 [v5-log-health](references/CHRONICLE.md#n-v5-log-health) · §12 [v5-exploitation](references/CHRONICLE.md#n-v5-exploitation) · §13 [v6-publish](references/CHRONICLE.md#n-v6-publish) · §14 [v7-probe-site](references/CHRONICLE.md#n-v7-probe-site) · §15 [v8-hidden-run](references/CHRONICLE.md#n-v8-hidden-run) · §16 [v9-tree-topmost](references/CHRONICLE.md#n-v9-tree-topmost) · §17 [v51-two-panel](references/CHRONICLE.md#n-v51-two-panel) · §18 [v10-plm-nav](references/CHRONICLE.md#n-v10-plm-nav) · §19 [v54-alphabet-dupes](references/CHRONICLE.md#n-v54-alphabet-dupes) · §20 [full-check-renders](references/CHRONICLE.md#n-full-check-renders)

# Мост на сайт (steklosfera33.ru / WordPress)

Закон — `D:\AI\.clinerules` (§3.2 свежая цитата, §4.2 `Z:` — только с разрешения владельца). Карта — `SKILL_index.md`. Плеер/S3D4 — `Prog\SKILL_prog_3d_viewer_edges.md`.
**Канонический дом эксплуатации (структура папки, запуск пульта, контракт API, режимы, push_player) — `Z:\PTC\Каталоги (сборки, деталировка...)\000_АВТОМАТИЗАЦИЯ\README.md`**; здесь — только дельта и грабли, портянки не дублируются (§0.1).

## 1. Дом файлов
`Z:\PTC\Каталоги (сборки, деталировка...)\000_АВТОМАТИЗАЦИЯ\`: `catalog_3d_sync.py`, два сниппета (`WP_СНИППЕТ_API_МОСТ.php` №1 серверный API, `WP_СНИППЕТ_3D_ПЛЕЕР.php` №2 плеер), `ЗАПУСК_МОСТ_НА_САЙТ.bat`, `site_bridge_config.json`, `product_map.json`, `sync_state.json`, `secrets\bridge_token.txt`, `creo_render\`, `backups\`, `README.md`.
Портативность (слово владельца 20.12.2026): нет жёстких путей `D:\`, только stdlib; bat находит Python probe-порядком (`py -3` → `python` → сетевой `pythonw`) и открывает `http://127.0.0.1:8770`. `PYTHONDONTWRITEBYTECODE=1` — не плодить `__pycache__` на `Z:\`.

## 2. ФАКТ доступа (20.12.2026, GET-пинги)
База = 200; `/wp-json/` = 404 (по редиректам тоже), `wp/v2/*`, `acf/v3/products` — 301→404. Анонимный REST недоступен → основной путь моста — приёмник в сниппете.

## 3. Форма сниппета (делта к README)
Файл начинается с `/**` без `<?php`; вывод HTML/CSS/JS — только nowdoc `<<<'HTML'`; ноль `?>`/`<?php` внутри. Токен — константа `BRIDGE_API_TOKEN` (`wp-config.php`) или env, сверка `hash_equals` по `X-Steklo-Token` → 403; сниппет в Code Snippets с **priority `1`** (`init priority 1` — иначе маршрутизация уходит до приёмника).

## 4. Клиент `catalog_3d_sync.py` (делта и грабли)
- Режимы: `--code`, `--all`, `--dry-run`, `--send` (без `--send` — печать без отправки, `:1503`), `--web` (пульт `0.0.0.0:8770`), `--probe-site`.
- Белый список разделов — `allowed_paths` в конфиге (10 префиксов `+`: `ChM, DF, DGK, KPG, KDG, KV, MPL, PPl, D, IO`); автоматических правил по `+`/`-` нет — список задаёт владелец.
- `product_map.json` — атомарная запись (`.tmp` + `os.replace`, `:834-838`).
- **Грабли:** varint-петля требует `i += 1` и guard по len; кириллица в консоли на cp1251 → `UnicodeEncodeError`, маркеры ASCII (`->`); Python ≥3.11 — глобальный `(?i)` внутри альтернативы запрещён, только scoped `(?i:...)`; `f.stat().size` → `st_size`; `parse_qs` form-urlencoded: пробел = `+`, поэтому `+` в имени раздела только как `%2B`.
- **Грабель 28.12.2026 (multipart):** значение поля не должно кончаться `\r\n` — CRLF перед delimiter принадлежит delimiter. Лишний `\r\n` → `400 mode` (`mode` сравнивается строго без `trim`, php `:634`), а `code` спасает `trim()` (`:630`) — симптом только на `mode`. Фикс `catalog_3d_sync.py:738-743`, закрывающий delimiter теперь `\r\n--boundary--`.

## 5. Порядок запуска
1) Сниппет №1 в Code Snippets (PHP), priority 1, `BRIDGE_API_TOKEN`; 2) `site_bridge_config.json` + `secrets\bridge_token.txt` на Z:; 3) `ЗАПУСК_МОСТ_НА_САЙТ.bat` → пульт 8770; 4) пробный `--dry-run`, боевая отправка — только по слову владельца.

## 6. Предложения по скиллам (правило №9)
- `Python\SKILL_python_hidden_run.md` / `Prog`: «varint-петли требуют `i += 1` и guard по len»; «ASCII-маркеры в консоли при cp1251».
- `CORE\SKILL_core_grabli_general.md`: «regex-флаги в Python ≥3.11 — только scoped `(?i:...)`»; «multipart: значение поля без завершающего `\r\n`».

## 7. Факты 21.12.2026 (V2)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v2-fakty)

## 8. Анти-бот Beget и маршруты (зонды 21.12.2026, ФАКТ)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-beget-routes)

## 9. V3: JSON API, журнал, UI (21.12.2026)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v3-json-api)

## 10. V4: два сниппета, push_player, clear_cache (21.12.2026, баттл DeepSeek)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v4-snippets)

## 11. V5: лог 7 дней, health, умный поиск, перезапуск пульта (21.12.2026)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v5-log-health)

## 12. Факты 21.12.2026 (V5-эксплуатация, пульт, бисекция sync-500)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v5-exploitation)

## 13. V6, 22.12.2026 (publish-приоритет, `--product-id`, защита `.s3d`)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v6-publish)

## 14. V7, 22.12.2026 — `--probe-site` + `?steklo3d_api=inspect_wp`
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v7-probe-site)

## 15. V8, 22.12.2026 — скрытый запуск, `allowed_paths` с +/-, дерево «как в Проводнике»
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v8-hidden-run)

## 16. V9, 22.12.2026 — эталон дерева 1 уровня + topmost «Обзор...» + `--test-all-ui`
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v9-tree-topmost)

## 17. V5.1 UI, 22.12.2026 — двухпанельный макет «как в Проводнике Creo»
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v51-two-panel)

## 18. V10, 22.12.2026 — чистка левой колонки и PLM Navigator
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v10-plm-nav)

## 19. V5.4, 22.12.2026 — алфавит, дубли, мульти-выбор
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-v54-alphabet-dupes)

## 20. ПОЛНАЯ ПРОВЕРКА МОСТА + СВЯЗЬ С РЕНДЕРАМИ (24.12.2026)
> → [references/CHRONICLE.md](references/CHRONICLE.md#n-full-check-renders)

## 21. V5.3+, 28.12.2026 — живой контракт (дом — README на Z:)
- Приёмник: `post_type='products'`, таксономия `products-categoies` (`php:93,168`), статусы `draft|publish` (`:134`), publish приоритетнее draft (`:89,121`), дубль-контроль по `catalog_number` (`:137`); автосоздание — `create_if_missing=true` → `apply=1` + `wp_insert_post` (`:187`).
- `action=preview` — только `thumb|gallery|both` (`:634`); стандарт пост-превью **940×940 + pHYs 39370** (1000 dpi, 24-bit, A2), raw-исходники рендера сохраняются.
- ФАКТ 28–29.12: сниппеты-тумблеры раздельные — `WP_СНИППЕТ_ORPHAN_MEDIA.php` id=14 (активен, залит), `WP_СНИППЕТ_TEXT_EDIT.php` id=15 (сегменты qTranslate `[:ru]…[:]` — по слову владельца 29.12). Пульт 8770: bind 127.0.0.1 + Origin-гейт + `SEND_LOCK` на POST; Origin/`SEND_LOCK` — внедряемые; .htaccess на `uploads/steklo3d-backups/textedit/` — рекомендован (был только .s3d); фильтр `*_users`/`*_usermeta` в DB-бэкапе — к внедрению.
- `push_player` — префлайт `player_preflight()` (`py:587,611`) перед отправкой, автобэкап кода сниппета в `wp_option` `steklo3d_snippet_backup_<id>` (`php:298`), `/api/push_player` с sha256 до/после.
- Пульт `GET /` → 200; бэкапы правок — `backups\backup_2026-12-28\`.
