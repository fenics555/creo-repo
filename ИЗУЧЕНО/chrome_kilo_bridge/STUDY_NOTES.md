# STUDY_NOTES — chrome_kilo_bridge (хроники, матрицы, живые факты)

> Конспект памяти дома (`CORE\CULTURE_files.md` §3). Сюда вынесены детали из `IDE\SKILL_ide_chrome_bridge.md` (сжатие до тонкого ядра 24.12.2026). Ядро правил — в самом скилле.

## 1. Живая матрица платформ (факт 10.12.2026; Kimi — за логином)

| Платформа | Ввод | Ответ (читать) | Вложения |
|---|---|---|---|
| Google AI Mode (`google.com/search.*udm=50`) | `textarea.ITIRGe` | в диалоге — `.mZJni`; `.uMrZF` = заголовок чата (не ответ) | «+» (aria «Добавьте файлы…») → menuitem «Добавить файлы» → общий `input[type=file]` (accept=""); `.md` читается |
| DeepSeek (`chat.deepseek.com`) | `textarea._27c9245` (tracker=true) | `.ds-assistant-message-main-content` → `.ds-markdown` | file-input; `.txt`/`.md` читаются; PNG доходят через `send_files --paths` + отдельный `send` |
| Qwen (`chat.qwen.ai`) | `textarea.message-input-textarea`; модель `[role="button"][aria-label="Select Model"]` → `.wms-list__name-text` «Qwen4-Max» | `.response-message-content` / `.custom-qwen-markdown` | скрытый file-input без клика → `ATTACHMENT_UNSUPPORTED` |
| GigaChat (`giga.chat`) | `textarea[placeholder*="Спросите ГигаЧат"]` | `[class*="MessageItem-styled__AssistantContent"]` | сайт: `.txt/.md/.pdf/.docx`; мост: DOM-set → `ATTACHMENT_UNSUPPORTED` |
| Алиса AI (`alice.yandex.ru`) | `textarea[placeholder*="Спросите"]` | `.MarkdownText` | drag-drop `FileOverlay`, `input[type=file]` нет → `ATTACHMENT_UNSUPPORTED` |
| LongCat (`longcat.ai/chat`) | `.chat-input [contenteditable="true"]` | `.v-chat-assistant-message` | file-input много типов → мост: DOM-set |
| Kimi (`kimi.com`) | `div.chat-input-editor[contenteditable="true"]` | чат за логином | `input[type=file]` accept="" |

- Заблокированы без прокси (guard `SITE_BLOCKED`): Gemini, ChatGPT, Claude, Grok, Perplexity. Guard ловит URL/тело/заголовок (`app-unavailable-in-region`, `not available in your region`, `не поддерживается…`) и короткую страницу у регион-хостов.
- Google AI Mode вложения: после «+» два `input[type=file]` — только-картинки (`accept^="image"`) и общий `accept=""`; ставить в `input[type=file]:not([accept^="image"])`.
- Google AI Mode чтение: `.uMrZF` — заголовок чата; тело — `.mZJni` (6027 символов раунда).
- Скорость чтения: `read` со стабилизацией ~0.6 с; GigaChat/Алиса ~0.65 с.
- Селекторы ответа: DeepSeek `.ds-markdown`/`.ds-assistant-message-main-content`; Qwen `.chat-response-message`/`.response-message-content` (шапка «Завершено размышление» — для голового текста `.response-message-content`).
- Область поиска `entry` — композер (`entry_radius` 360, `extension/selectors.json:6`); при 27 `button[aria-label*="Добав"]` в DOM вьюпорт-композер 1.
- `withLease`: deadline 9 с (`EXT_DEADLINE_MS`, `extension/background.js:21`), TTL 11 с (`LEASE_TTL_MS`, `:22`).

## 2. Механизмы вложений по платформам (10.12.2026) + Qwen-«танец»

| Платформа | Точка входа | Input | Статус |
|---|---|---|---|
| DeepSeek | file-input в composer | `input[type=file]` (accept `.txt/.md`; картинки тем же) | РАБОТАЕТ |
| Google AI Mode | «+» → menuitem «Добавить файлы» | два input; ставить в `input[type=file]:not([accept^="image"])` | РАБОТАЕТ |
| Qwen | `div.mode-select-open` (addBold) → «Загрузить вложение» | `input#filesUpload` | UI есть; DOM-set+change не регистрирует → текстовый fallback |
| GigaChat | `input[type=file]` | DOM-set | UNSUPPORTED (нужен клик) |
| Алиса AI | drag-drop `FileOverlay` | input нет | UNSUPPORTED |
| LongCat | `input[type=file]` | DOM-set | ответ читается; вложение не тестировано |
| Kimi | `input[type=file]` accept="" | чат за логином | не проверено |

Qwen upload «танец» (10.12.2026): 1) «+» = `div.mode-select-open` — клик реальным CDP mouse; 2) пункт «Загрузить вложение» = `.mode-select-dropdown-item-name` — реальный клик; 3) открывается нативное окно Windows, `DOM.setFileInputFiles('#filesUpload')` ставит файлы, но окно блокирует отправку — закрыть Esc/«Отмена» вручную; 4) не верить `input.files.length` — признак чип в composer; 5) ждать чип до 30 с, затем текст + клик `.send-button`; 6) нет чипа — текстовый fallback; 7) файлы `.txt`-копии; 8) UI сравнения — выбрать содержательный (левый).

Trusted-клик по «+»/menuitem — только через `withLease`; `pierce` — при `shadow: closed` (Google) или 0 совпадений в светлом DOM.

## 3. MV3-расширение (11.12.2026, SPEC `log\urn\cline\bridge_ext_battle\SPEC_bridge_mv3_extension.md`)
- Установка — однократная ручная unpacked с публичным `key`; приватный `.pem` не в репо.
- `background.service_worker` — единственный сетевой узел; транспорт HTTP long-poll 20 с к 11520; дисковых очередей нет.
- `content.js` — оркестратор ISOLATED; `world:"MAIN"` — только файловые операции; `args` — JSON-serializable.
- Trusted-click — точечно `chrome.debugger` (attach→dispatch→detach); при открытом DevTools attach невозможен; DeepSeek — клик не нужен.
- Очередь ext — карта в памяти `ext_transport.py` (1 задача/`tab_id`), `max_concurrent_polls=12`; реестр — `chrome.storage.session`, pending — `chrome.storage.local`; F5 → `stale_after_reload`, повтор запрещён (`STALE_TASK`/`DUPLICATE_SEND`).
- CDP 9222 — fallback до Stage 7; при `transport_mode=="ext"` `launch`/`tab_open` — `NOT_APPLICABLE`.

## 4. Живые факты 23.12.2026 (DeepSeek-батл: рёбра Creo)
- Пульт ext считает клиента живым только по поллу **с `tab_id`** (`ext_transport.py:55-72`); `tab_id=null` → 204, но «offline».
- `content.js` не внедрён (вкладка до расширения) → `deliver()` внедряет через `chrome.scripting.executeScript` и повторяет.
- Reload расширения: общая кнопка «Обновить» сверху; версия в манифесте (`1.0.1`), лог SW `[kb] v1.0.1 poll tab=…`.
- После перезапуска пульта SW не возобновляет полл — нужен reload расширения; пульт при активном мосте не перезапускать.
- Кодировка: текст слать `send --text-file` (UTF-8) или JSON с `ensure_ascii`; иначе кириллица → «абракадабра».
- Отправка: `send_files` (≤5) только ставит чипы; текст — отдельным `send`; Enter отправляет после загрузки чипов (ждать ~10 с), иначе `NO_POST_FACTUM`; ответ — по НОВОМУ `sha256`.
- DeepSeek: `display="shadewithedges"` включает рёбра; `RunMacro(ProCmdEnvShadedEdges)` — fallback; `enable_ambient_occlusion` на окно модели не влияет (AO — только GUI PhotoRender); `Window.Refit()` в Creo 13 нет.
- **Вложения: два лимита.** Мост режет 5 за `send_files` (`bridge_core.py:616` → `ATTACHMENT_TOO_MANY_FILES`); DeepSeek принимает до 20 вложений, но модель читает ≤10 (слово владельца 23.12.2026) — практика: **≤10 файлов на ОДНО сообщение** (два `send_files` по 5 + один `send` текста), не больше 20 в композере.
- **Чипы КОПЯТСЯ** между сообщениями; `chip_remove` на DeepSeek не работает (`CHIP_STILL_PRESENT`, `clicked:'div'`); рабочая чистка — `bridge_cli.py navigate --url <chat_url>` (история сохраняется, композер очищается).
- `send` вернул `NO_POST_FACTUM` — нормальный шаг: текст в композере; дожать `exec key --selector "textarea._27c9245" --key Enter` → `read` (по новому `sha256`).
- `set_ok: true` с `leaf: null` (`files_len_untrusted`) — доставка чипа НЕ подтверждена; подтверждение — leaf-чип в DOM (`content.js:414-416`).
- `read` с тем же `sha256`, что у ответа предыдущего раунда = новый send не доставлен; ответ раунда — только по новому `sha256` + содержательному ответу.
- Отправка: native setter + Enter, клик-фолбэк; дедуп по `sha256+tab_id`. DeepSeek/Qwen/Алиса — дождаться финала (thinking/«Завершено размышление»).
- Анти-стриминг: `_stabilized_read` — два совпадающих замера через ~0.6 с без незавершённого thinking.
- Без `[BRIDGE:]`: исходящий текст чистый; анти-эхо/дедуп по `sha256` в журнале (`recent_sent_sha`); `[ADVISOR_DATA]` в send запрещён (`strip_advisor_envelope`/`SEND_REFUSED`).
- Платформенные правила — `PLATFORM_SELECTORS`/`platform_of()` в `cdp_chrome.py`; конфиг-селекторы — только fallback.

## 5. Кросс-консилиум (2+ платформы)
1. Полный консилиум на каждой платформе отдельно (пакеты, чтение, реакция). 2. Каждая сторона получает отчёт другой вложением → раунд 1: где согласна/оспаривает. 3. Раунд 2: обмен ответами на критику, кто изменил позицию. 4. Раунд 3: схождение — `Согласовано/Спорно`, топ-10 правок, 3 вопроса владельцу. 5. Итог сразу в `tmp\log\reports\`; ответы в урну (`x1..x3_*_answer.txt`). 6. Не сглаживать; приоритеты решает владелец.

## 6. Хвост батла 19.12.2026
- `send --text_file` может вернуть `EXT_TIMEOUT`, но доставка — только `content_present` с новым `sha256`.
- Ответ советника — сразу в урну темы до анализа; r14: `D:\AI\tmp\log\urn\kilo\3d_visual_battle_with_originals\r14_answer.txt`.
- Визуальный батл: целевая вкладка строго `1484912425`; переключение не допускается.
- **send_files НЕ повторять (23.12.2026):** каждый вызов добавляет комплект чипов (4 повтора = дубли, «не более 20»). При `EXT_TIMEOUT`/`NO_POST_FACTUM` повторять ТОЛЬКО send текста и Enter; вложения не переприкладывать; сверять число чипов.

## 7. Консилиум-формула и пакеты (перенесено из ядра для полноты)
- Приветствие (только новый диалог): «Я — Kilo. Тема: <краткая>. Формат: инженерная дискуссия по раундам, проверяем тезисы фактами.»
- Пакеты (>5 файлов): объявить «Всего M, пакет 1–5 из M»; отправить → прочитать ответ; реакция по формуле → следующая пачка; последняя «11–M из M, последняя» → финальный раунд.
- Формула раунда: тезис одной строкой; проверка `§`/`файл:строка` (нет цитаты → «НЕТ ДАННЫХ»); вердикт принято/частично/отклонено + почему; следующий вопрос-проба.
