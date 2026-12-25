---
name: prog_wp_3d_bridge
system: Prog
description: Use when: «Мост на сайт» steklosfera33.ru — синхронизация каталога и .s3d (S3D4) с WordPress, PHP-сниппет Code Snippets, приёмник по токену, веб-пульт 8770, портативность на шаре Z:.
when: мост на сайт, steklosfera33, WordPress, wp-json, Code Snippets, ACF, model_3d_s3d, catalog_3d_sync, каталожный шифр, STEKLO3D_SYNC_TOKEN, портативный пульт
priority: high
date: 22.12.2026
executor: Kilo
---

## Справочник (references/)

Хроники и справочные таблицы §7–§20 перенесены дословно в [references/CHRONICLE.md](references/CHRONICLE.md):
- §7 → [v2-fakty](references/CHRONICLE.md#n-v2-fakty)
- §8 → [beget-routes](references/CHRONICLE.md#n-beget-routes)
- §9 → [v3-json-api](references/CHRONICLE.md#n-v3-json-api)
- §10 → [v4-snippets](references/CHRONICLE.md#n-v4-snippets)
- §11 → [v5-log-health](references/CHRONICLE.md#n-v5-log-health)
- §12 → [v5-exploitation](references/CHRONICLE.md#n-v5-exploitation)
- §13 → [v6-publish](references/CHRONICLE.md#n-v6-publish)
- §14 → [v7-probe-site](references/CHRONICLE.md#n-v7-probe-site)
- §15 → [v8-hidden-run](references/CHRONICLE.md#n-v8-hidden-run)
- §16 → [v9-tree-topmost](references/CHRONICLE.md#n-v9-tree-topmost)
- §17 → [v51-two-panel](references/CHRONICLE.md#n-v51-two-panel)
- §18 → [v10-plm-nav](references/CHRONICLE.md#n-v10-plm-nav)
- §19 → [v54-alphabet-dupes](references/CHRONICLE.md#n-v54-alphabet-dupes)
- §20 → [full-check-renders](references/CHRONICLE.md#n-full-check-renders)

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
> Полное содержимое §7 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v2-fakty)

## 8. Анти-бот Beget и маршруты (зонды 21.12.2026, ФАКТ)
> Полное содержимое §8 → [references/CHRONICLE.md](references/CHRONICLE.md#n-beget-routes)

## 9. V3: JSON API, журнал, UI (21.12.2026, слово владельца)
> Полное содержимое §9 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v3-json-api)

## 10. V4: два сниппета, push_player, clear_cache (21.12.2026; баттл DeepSeek 5 раундов)
> Полное содержимое §10 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v4-snippets)

## 11. V5: лог 7 дней, health, умный поиск, перезапуск пульта (21.12.2026, слово владельца; по локальным бэкапам)
> Полное содержимое §11 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v5-log-health)

## 12. Факты 21.12.2026 (V5-эксплуатация, пульт, бисекция sync-500)
> Полное содержимое §12 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v5-exploitation)

## 13. V6, 22.12.2026 (publish-приоритет, `--product-id`, защита `.s3d`, живая приёмка) — слово владельца
> Полное содержимое §13 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v6-publish)

## 14. V7, 22.12.2026 — штатная разведка `--probe-site` + `?steklo3d_api=inspect_wp` (слово владельца)
> Полное содержимое §14 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v7-probe-site)

## 15. V8, 22.12.2026 — скрытый запуск, `allowed_paths` с +/-, дерево «как в Проводнике» (слово владельца)
> Полное содержимое §15 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v8-hidden-run)

## 16. V9, 22.12.2026 — эталон дерева 1 уровня + topmost «Обзор...» + Супер-тест `--test-all-ui` (слово владельца)
> Полное содержимое §16 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v9-tree-topmost)

## 17. V5.1 UI, 22.12.2026 — двухпанельный макет «как в Проводнике Creo» (слово владельца)
> Полное содержимое §17 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v51-two-panel)

## 18. V10, 22.12.2026 — финальная чистка левой колонки и PLM Navigator (слово владельца, dir=BRIDGE_PURE_EXPLORER_PLUS_AND_PLM_NAV)
> Полное содержимое §18 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v10-plm-nav)

## 19. V5.4, 22.12.2026 (dir=PLM_DB_S3D_RECON_AND_PLUS_SECTIONS) — алфавит, дубли, мульти-выбор
> Полное содержимое §19 → [references/CHRONICLE.md](references/CHRONICLE.md#n-v54-alphabet-dupes)

## 20. ПОЛНАЯ ПРОВЕРКА МОСТА + СВЯЗЬ С РЕНДЕРАМИ (24.12.2026)
> Полное содержимое §20 → [references/CHRONICLE.md](references/CHRONICLE.md#n-full-check-renders)
