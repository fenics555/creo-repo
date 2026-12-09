---
name: prog_agent_web_ui
system: Prog
description: Use when: правится веб-витрина Агента v16 (ui/index.html, ui/app.js, ui/style.css), авторизация/токены, Master-Detail, визуальный редактор settings.json, переходы /plm/ и plm_chat_context
when: Агент v16, веб-витрина, index.html, app.js, authExpired, no token, Master-Detail, визуальные настройки, settings.json, /plm/, plm_chat_context, Playwright витрины
priority: high
date: 09.12.2026
executor: Кило
---

# ВЕБ-ВИТРИНА АГЕНТА v16 — архитектура и грабли

Живой код: `D:\AI\tools\agent\ui\index.html`, `ui\app.js`, `ui\style.css`; HTTP — `http_handlers.py`,
`web\registry.py`, `web\routes_*.py`. Закон — `D:\AI\.clinerules`; этот скилл только про UI-слой.

## 1. Слои

```
ui/index.html  →  ui/app.js (api(), state, screens)  →  /api/* + /tool  →  web/routes_* → движки
ui/plm/*       →  /api/plm/* (PLM Navigator, см. Prog\SKILL_prog_plm_nav.md)
```

- `app.js` — IIFE: функции не глобальны, наружу только DOM/события; `$()` — `getElementById`.
- Все запросы идут через `api(path, body?, cb?, errCb?)`; заголовок `X-Token`; `AbortController` 45 с.
- Долгие опросы (`pollSteps`, router) — **один** `setInterval` на страницу; при повторном входе не плодить.

## 2. Авторизация (эталон 09.12.2026)

- `TK = localStorage.getItem('agent_token')`, `ME = null`, `AUTH_DEAD`.
- Старт: `initSession()` → `/status`; если `d.user` пуст — `authExpired(...)`, иначе `ME=d.user` и `showApp()`.
- `api()` при HTTP **401**: токен стереть, `app` скрыть, `login-screen` показать, плашку `login-note`;
  для `/login` 401 не рекурсировать. `errCb` после 401 не вызывать (иначе `alert("no token")`).
- В шапке по умолчанию пусто и кнопка **«Войти»**; `admin`/`Администратор`/`Выйти` в HTML не хардкодить.
- `closeLogin()` без валидного токена не пускает в `app`; `logout()` чистит `TK/ME/localStorage`.
- Вход: `POST /login {login,pw}` → `{ok,token,...}`; при успехе `TK=d.token`, `showApp()`.

**Грабли:** 401 на фоновом таймере = повторные окна входа; не вызывать `authExpired` из `errCb` 401-же;
пустой `ME` при живом токене = «Выйти» без пользователя; изображения с `X-Token` — только через fetch+blob,
`<img src>` не умеет заголовок.

## 3. Master-Detail подпрограмм и инструментов

- Слева — список (`340px`), поиск/группы **фильтруют локально** (`renderPrograms`), не дёргают `/api/programs`
  на каждое нажатие; первая программа открывается автоматически.
- Справа — карточка: README (`/api/program_readme`), контракт (`/api/program_contract`), команды
  (`/api/tool api_call schema`), настройки, лог, отчёты, быстрые кнопки.
- При переключении **сначала очищать** старые `PROG_CONTRACT/PROG_SETTINGS/форма/лог/отчёты/quick`,
  затем грузить новое; все колбэки проверяют `CUR_PROG.id === id` (гонка).
- Инструменты: клик → форма `params`, write требует `apply`, кнопка «Настройки родительской программы».

## 4. Визуальный редактор settings.json

- `GET /api/omni/settings?prog=<id>` → `{ok,data}`; `POST /api/omni/settings {prog,key,value}` — по одному
  изменённому ключу, с бэкапом на сервере.
- Тип поля из `contract.inputs`: bool→checkbox, int/number→number, paths/list→textarea, object→JSON.
- Режим «Сырой JSON»: `<textarea>` + `JSON.parse`; сохранение только изменённых ключей
  (`JSON.stringify(new) !== JSON.stringify(orig)`); сообщение «изменений нет» без записи.
- `SettingsTable` (`ui_common`) — Tk-аналог; веб-редактор должен давать точку «изменено» и откат.

## 5. Переходы `/` ↔ `/plm/` и чат-контекст

- В шапке `/plm/`: `<a class="back" href="/">← В пульт Агента</a>`; в меню Агента — ссылка `PLM Navigator`.
- PLM-карточка: `localStorage.setItem('plm_chat_context', JSON.stringify({...}))` и
  `window.open('/?plm_context=1')`; `showApp()` читает ключ, удаляет его и подставляет draft в `#chat-input`.
- Контекст: `model/designation/name/rev/material/kind/n_down/n_up/path`; без выдуманных полей.

## 6. Проверки и грабли

- `node --check ui\app.js`, `dev\ui_check.py`, `dev\ui_probe.py`, Playwright: логин, протухший токен,
  401 на действии, Master-Detail, форма настроек, `/plm/`, `console.error = 0`.
- Не читать `ui\app.js` целиком в отчёт — искать функции `api/auth/loadPrograms/renderCard`.
- Не вызывать `/api/programs` из `input` поиска; не держать `CUR_PROG` без очистки; не ставить
  `innerHTML` с неэкранированными `designation/name` (`esc()`).
- `loadPrograms(true)` — обзор; полный `loadPrograms()` — вкладка «Подпрограммы».
