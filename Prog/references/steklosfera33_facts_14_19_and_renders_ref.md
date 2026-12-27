# SKILL_prog_steklosfera33_site (reference)

> Нарезка F-3 (проход 4, 27.12.2026): main [SKILL_prog_steklosfera33_site.md](../SKILL_prog_steklosfera33_site.md) — оглавление и якоря; сюда перенесено дословно: §14–§19.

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