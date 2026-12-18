---
name: fennotkvn-continuation
system: FENnotKVN
description: Use when: продолжение направления FENnotKVN — почему локальная нога буксовала, что помогло, порядок доведения до конца (направление НЕ конечное).
when: FENnotKVN, продолжение, локальная модель, qwen3.8, нога, handover, T01, AVD, llm_router, этап, roadmap
priority: high
date: 04.12.2026
executor: Kilo
---
# FENnotKVN — продолжение направления (направление НЕ конечное)

> Закон `.clinerules`; карта направления `FENnotKVN\SKILL_fennotkvn_index.md`; T01-скилл `FENnotKVN\SKILL_fennotkvn_t01.md`; находки `FENnotKVN\SKILL_fennotkvn_findings.md`; дорожная карта `D:\AI\ЭСТАФЕТЫ\PLAN_FENNOTKVN.md`, сдача `ESTAFETA_FENNOTKVN.md`.

## 1. Статус: направление продолжается
Пройдены Этапы 1–5.3 и 7–11 (локальные ноги qwen3.8, окно 200k): Windows-ядро+GUI, Android-клиент, фирменный дизайн, T01 (universal: WG `.conf`/`vless://`/`trojan://`), прямой прокси + IG-проба, X/Twitter, анимация планеты. Нога 11 (этап 2): DoH DNS `ipv4_only` + guard типа outbound, тесты **69/69**. Открыт **Этап 6** (сверка скиллов с кодом). Направление НЕ финальное — новые ноги продолжают по `PLAN_FENNOTKVN.md`. Нога 12 (05.12): WARP-регистрация `/v0a2483/reg` через C03 пробита, но WG-туннель WARP режется по UDP; свободные узлы мертвы (0/59 по всем типам) → архитектура: быстрый DPI (W01/C02/C03) + мгновенный импорт личного ключа T01; единый стандарт анимации (Выключено/Подключение/Активно); каркас Android `libbox.aar` и iOS SwiftUI; тесты 71/71.

## 2. Почему локальная нога буксовала
1. **Живая IG-проверка T01 (ФАКТ).** Production-проба идёт urllib через HTTP-прокси → резолвит `www.instagram.com` локально; на линии он НЕ резолвится (DNS-блок) → проба падала ещё до соединения. Нужна секция `dns` с remote DoH через туннель (см. t01-скилл §3).
2. **Парсер `outbounds` (ФАКТ).** В массив попадал полный конфиг/невалидный тип → `unknown outbound type:`. Нужен guard (t01-скилл §4).
3. **Слабые источники (ФАКТ).** Был только `barry-far`; нужны verified (`0xRadikal`, `Au1rxx`). Авто-парсинг нестабильных подписок НЕ развиваем.
4. **AVD под локальной LLM (ФАКТ).** Графический эмулятор из агента при работающей локальной LLM → OOM/зависание ПК. Android проверять юнит-тестами; эмулятор — ручные bat владельца.
5. **Делегирование на локальной модели (ФАКТ).** Баг tool-passthrough `llm_router`: субагент `task` завершается с пустым `task_result`; прямой Strata 18500 с tools работает.
6. **Преждевременные сборки (ПРЕДПОЛОЖЕНИЕ → правило).** Пересборка APK/Portable/`subtree split` по ~20 мин на цикл съедает окно. Собирать ОДИН раз в финале.

## 3. Что помогло (рабочий метод)
- Verified-источники + reality-first + TCP-ping 2 c + живая IG-проба через sing-box.
- DoH DNS через туннель (`detour` + `ipv4_only`) для production-пути.
- Guard типа outbound (`validate_outbound_type`).
- Живой стенд `probe_ab_live.py` (rdns) — для отбора узлов; production-путь проверять ОТДЕЛЬНО.
- `windows\tests\test_fennotkvn.py` — обязателен после каждой правки Windows-модуля.

## 4. Порядок доведения (чек-лист следующей ноги)
1. Прочитать: `.clinerules`, `repo\SKILL_index.md`, `FENnotKVN\SKILL_fennotkvn_index.md`, `SKILL_fennotkvn_t01.md`, `SKILL_fennotkvn_findings.md`, `PLAN_FENNOTKVN.md`, `ESTAFETA_FENNOTKVN.md`; проверить INBOX/сторожа.
2. Живая проверка владельцем окна `start_FENnotKVN.bat` на Instagram и X (T01 с рабочим узлом/своим ключом).
3. Этап 6: сверка скиллов с кодом (правка скиллов — только по слову владельца).
4. Android: живая проверка владельцем через ручные bat (не из агента).
5. ФИНАЛ (один раз, по слову): сборка APK, Portable, `subtree split`/push.

## 5. Открытые пункты
- Глобальный `repo\SKILL_index.md` содержит чужую незакоммиченную правку (`SKILL_ide_PLAN_AUTO.md`) — не подметать (`CORE\SKILL_core_parallel_legs.md`).
- `tools\FENnotKVN` — незакоммиченные правки (gui/warp_gen/test/config/README/.gitignore) + untracked `probes_top.json` (2), `test_x25519.py`.

## 6. Связи
- Технический T01: `FENnotKVN\SKILL_fennotkvn_t01.md`.
- Поведение линии и источники: `FENnotKVN\SKILL_fennotkvn_findings.md`.

## 7. Приоритеты после живой разведки 18.12.2026
1. Реальный `settings/t02_config.json` — для WAF/страна (ChatGPT/OpenAI/Anthropic/DeepSeek 403); файл генерится импортом ключа T02, в чистом checkout отсутствует (норма, не баг).
2. Подключить `winws2.exe` (профиль `engine:winws2`, `--lua-desync`/`--out-range`/`--payload`) — сейчас лежит без дела.
3. Убрать дрейф `config.active_profile` (на диске `W01`, скиллы заявляют дефолт `AUTO`).
4. Дополнить `list-youtube.txt` hostlist W01/W02 доменами `twitch.tv`, `soundcloud.com`, `discord.com` (SNI drop/RST), а `googlevideo` не считать blackhole.
5. Заменить статичный `probes_top.json` в AUTO на `rule_set`/geosite; РФ/видео — `direct`.
6. Метод замера линии — `fennotkvn_line_probe`; выбор транспорта — `fennotkvn_transports`.
