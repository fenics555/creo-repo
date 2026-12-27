# SKILL_prog_steklosfera33_site (reference)

> Нарезка F-3 (проход 4, 27.12.2026): main [SKILL_prog_steklosfera33_site.md](../SKILL_prog_steklosfera33_site.md) — оглавление и якоря; сюда перенесено дословно: §4–§6.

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