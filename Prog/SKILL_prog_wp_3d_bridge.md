---
name: prog_wp_3d_bridge
system: Prog
description: Use when: «Мост на сайт» steklosfera33.ru — синхронизация каталога и .s3d (S3D4) с WordPress, PHP-сниппет Code Snippets, приёмник по токену, веб-пульт 8770, портативность на шаре Z:.
when: мост на сайт, steklosfera33, WordPress, wp-json, Code Snippets, ACF, model_3d_s3d, catalog_3d_sync, каталожный шифр, STEKLO3D_SYNC_TOKEN, портативный пульт
priority: high
date: 20.12.2026
executor: Kilo
---

# Мост на сайт (steklosfera33.ru / WordPress) — V1, 20.12.2026

Закон — `D:\AI\.clinerules` (§3.2 свежая цитата, §4.2 `Z:` — только с разрешения владельца).
Карта — `SKILL_index.md`. Плеер/S3D4 — `Prog\SKILL_prog_3d_viewer_edges.md` (дом канона камеры и 1:1).

## 1. Дом файлов (шара, портативный контур)
- `Z:\PTC\Каталоги (сборки, деталировка...)\000_АВТОМАТИЗАЦИЯ\` — `WP_СНИППЕТ_3D_ПЛЕЕР.php`, `catalog_3d_sync.py`, `ЗАПУСК_МОСТ_НА_САЙТ.bat`, `site_bridge_config.json`, `README_3D_САЙТ.txt`.
- Портативность (слово владельца 20.12.2026): нет жёстких путей `D:\`; пути — только относительно скрипта (`Path(__file__).parent`, config `catalog_root: ".."`); Python-зависимости — только stdlib (`urllib.request`, `http.server`, `json`, `pathlib`) без pip; bat находит Python probe-порядком (`py -3` → `python` → `if exist` сетевой pythonw), открывает `http://127.0.0.1:8770`.

## 2. ФАКТ доступа (20.12.2026, GET-пинги)
- База `https://steklosfera33.ru/` = 200; `/wp-json/` = **404** (по редиректам тоже 404); `wp/v2/posts`, `wp/v2/types`, `acf/v3/products` — 301→404. Анонимный REST API недоступен.
- Поэтому основной путь моста — НЕ REST, а приёмник в PHP-сниппете (он работает даже при отключённом `/wp-json/`).

## 3. Сниппет Code Snippets — обязательная форма
- Файл начинается с `/**` без `<?php` (scope Code Snippets); вывод HTML/CSS/JS — только nowdoc `<<<'HTML' ... HTML;` (кавыки обязательны: `$` JS не интерполируется); ноль тегов `?>`/`<?php` внутри — иначе eval-режим ломает сниппет (проверено скриптом: `?>`=0, `<?php`=0, скобки 177/177, nowdoc 3/3, UTF-8 без BOM).
- Приёмник: `const STEKLO3D_SYNC_TOKEN` (L9), хукос `admin_post_nopriv_steklo3d_sync`/`admin_post_steklo3d_sync`+`init` с guard-флагом, проверка `hash_equals` по `X-Steklo-Token` → 403; POST multipart `code`+`file`; товар CPT `products` по ACF `catalog_number`, фолбэк title/slug; `media_handle_sideload()`; запись в `model_3d_s3d` (`update_field`/`update_post_meta`); JSON-ответ со ссылкой на товар.

## 4. Синхронизатор `catalog_3d_sync.py` (V1)
- Режимы: CLI `--code DF-401-XXX`, `--all`, `--dry-run`; веб-пульт `--web` на `0.0.0.0:8770` (LAN) с таблицей папок каталога (шифр, .s3d, размер, версия магии, число состояний) и кнопкой «Отправить на сайт».
- Разбор заголовка `.s3d` — собственная varint-петля (зеркало `mesh_codec.py:101–130`), импорт `mesh_codec` запрещён (портативность).
- **Грабли:** varint-петля обязана иметь `i += 1` и guard по длине; консольный вывод кириллицы на cp1251 даёт `UnicodeEncodeError` — маркеры в консоли ASCII (`->`), полный текст — в файл.
- Dry-run-эталон (20.12.2026): `DF-401-002.s3d · 125177 B · S3D4 · состояний 2` — сеть не трогается.

## 5. Запуск (порядок)
1) Вставить сниппет в Code Snippets (PHP-тип), задать `STEKLO3D_SYNC_TOKEN`.
2) На Z: заполнить `site_bridge_config.json` (тот же токен).
3) С любого ПК LAN: `ЗАПУСК_МОСТ_НА_САЙТ.bat` → пульт 8770.
4) Пробная синхронизация: `python catalog_3d_sync.py --dry-run --code DF-401-002`, затем реальная отправка (POST) — только по слову владельца.

## 6. Предложения по скиллам (правило №9)
- `Python\SKILL_python_hidden_run.md` / `Prog`: добавить «varint-петли требуют `i += 1` и guard по len»; «ASCII-маркеры в консоли при cp1251».
- `SKILL_index.md`: строка на этот скилл добавлена (20.12.2026).
