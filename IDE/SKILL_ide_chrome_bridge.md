---
name: ide-chrome-bridge
system: IDE-агенты
description: Use when: связь Kilo Code с внешним браузерным чатом через chrome_kilo_bridge (пульт, CDP 9222, четыре моста Закона №7). Грабли пути: профили Chrome v158, React value-tracker, пост-фактум, анти-петля, привязка окна, приёмка Этапа 7.
when: chrome_kilo_bridge, CDP, remote-debugging-port, junction, value-tracker, post-factum, web пульт, 11520, 11521, bridge_session.json, анти-петля, home_log gate
priority: high
date: 10.12.2026
executor: Kilo
---

# Kilo Code ↔ браузерный чат (chrome_kilo_bridge)

0. Закон и маршруты: `D:\AI\.clinerules` (ссылка, не пересказ), карта `SKILL_index.md`. Дом программы — `D:\AI\tools\chrome_kilo_bridge`.

## 1. Порты и профили Chrome v158
- На основном профиле `User Data` порт `--remote-debugging-port` заблокирован политикой Chrome. Рабочий обход: junction `chrome_profile_main` → `User Data` + порт 9222, либо отдельный профиль моста (`profile_mode`). Junction не дублировать.
- Веб-пульт: `http://127.0.0.1:11520` (`ui_port` в `config.json`); при приёмке держит резерв `11521`. Сервер пульта — tracked background process, сервер грузит код при старте: после правки ядра пульт обязательно перезапустить.
- UI-ответ всегда разбирать через корневой `ok`, содержимое — через `result`; `result.ok` не существует.

## 2. React value-tracker и отправка
- В React-чатах (DeepSeek, Qwen, AI Studio) прямое `el.value = text` игнорируется value-tracker'ом. Только нативный сеттер: `Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set` (fallback `HTMLInputElement`) + события `input` и `change`.
- Статус `ok` — только после пост-фактум: поле очищено ИЛИ сообщение с отправленным текстом появилось в DOM. Post-factum не считает элементами ответа сами поля ввода (на Qwen класс `message-input` дал ложное «отправлено») — исключать элементы с `input` в классе. Без подтверждения — честный `NO POST-FACTUM`, UI не пишет «отправлено».
- Селекторы ответа — только по живому факту DOM (§3.2 закона): DeepSeek — `.ds-markdown`, `.ds-assistant-message-main-content`, `.ds-message`; Qwen — `.chat-response-message`, `.response-message-content`, `.custom-qwen-markdown`.
- Анти-футер guard при чтении: не цеплять дисклеймеры/футер страницы вместо ответа модели; `.chat-response-message` включает шапку «Завершено размышление» — для голового текста брать `.response-message-content`.

## 3. Анти-петля и привязка окна Kilo Code
- Жёсткая привязка к своей `session_id` (`bridge_session.json`), выбор по `time_created DESC`; глобальный `ORDER BY time_updated DESC` запрещён (формула и запрет — дом `IDE\SKILL_ide_window_measure.md` §2, здесь — ссылка).
- Повторный хеш отправленного текста — отказ guard'ом (анти-петля, зафиксирована smoke).
- Авто-пауза моста: заполнение окна ≥85% (порог пульта) или наличие ключевого вопроса владельцу.

## 4. Четыре моста управления (Закон №7) и приёмка Этапа 7
- Точки входа: CLI, HTTP (`/api/tabs`, `/api/read`, `/api/send`, `/api/daemon/*`, `/api/config`, `/api/journal`, `/api/status`), файловый API, Web UI — все четыре обязательны.
- Приёмка: живой сквозной цикл send→ответ→read на реальной чат-вкладке; UI click-through, негативы (пустой текст, неверный JSON), `console.errors = 0`; `node --check`, `py_compile`, `smoke_bridge.py`, тесты-гарды в `tests\`; гейт `python D:\AI\tools\agent\home_log.py --gate --since <ts> --program chrome_kilo_bridge` → `ok:true, errors=0`.
- Не коммитить: `config.json`, `journal\`, `logs\`, `state.json`, `tests\fixtures\` (артефакты). Коммит — строго по pathspec.
