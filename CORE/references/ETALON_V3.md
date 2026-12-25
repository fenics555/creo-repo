# ЭТАЛОН V3 — архитектура модулей и шины связи дома

> Детальный стандарт (справочник). Скиллы `CORE\SKILL_core_api.md` и `Prog\SKILL_prog_tool_template.md` ссылаются сюда; здесь — точные поля, структуры и контракты.
> База — 6 мировых практик (первоисточники прочитаны 25.12.2026):
> 1. Hexagonal / Ports & Adapters — A. Cockburn, HaT Technical Report 2005.02 (alistair.cockburn.us/hexagonal-architecture).
> 2. JSON-RPC 2.0 Specification — jsonrpc.org/specification (2010-03-26, upd. 2013-01-04).
> 3. Stripe Idempotent Requests — docs.stripe.com/api/idempotent_requests.
> 4. Health Check Response Format for HTTP APIs — IETF draft-inadarei-api-health-check-06 (2021-10-16).
> 5. OpenTelemetry Traces — opentelemetry.io/docs/concepts/signals/traces.
> 6. Kubernetes Service / Service Discovery — kubernetes.io/docs/concepts/services-networking/service.
> Один факт — один дом: числовые лимиты каркаса (`keep_out=200`, `_purge_stale_in(600)`) живут в `SKILL_core_api.md`; здесь — контракты сообщений и сервисных ручек.

## 1. Hexagonal Architecture — ядро изолировано от каналов (Ports & Adapters)

Из статьи Кокберна: приложение должно работать **без UI и без БД**, чтобы его можно было гонять автотестами, поднимать при недоступной БД и связывать с другими программами без человека. Логика не протекает наружу: «inside» не должно протекать в «outside».

- **Ядро** (`engine.py` / `<tool>.py`) не знает, откуда пришёл вызов и куда уйдёт результат. Доменная команда на входе → доменный результат на выходе. Внутри ядра нет `sys.argv`, `http`, `api\in`, `Tk`.
- **Порты** — purposeful conversation: контракт по НАЗНАЧЕНИЮ, а не по технологии (не «порт Chrome», а «порт управления»). Два класса:
  - **primary / driving** (вход, «слева»): CLI, GUI, HTTP, файловый API, Агент, Chrome, PLM — то, что запускает приложение;
  - **secondary / driven** (выход, «справа»): БД, файлы, внешние сервисы — то, что приложение само дёргает.
- **Адаптеры** — по одному на технологию у каждого порта: `<tool>_api_adapter.py`, HTTP-роут, CLI-обёртка, GUI-кнопка, mock-БД. Адаптер переводит технологию в вызов порта и обратно; содержит только перевод, не логику.
- **Направление зависимостей:** адаптер импортирует ядро; ядро адаптер НЕ импортирует. Смена адаптера не меняет ядро.
- **Переносимость:** пути от корня модуля (`Path(__file__).resolve().parent`), без `D:\AI\`, `Z:\`, `C:\`. Перенос папки на другой ПК/диск меняет только конфигурацию окружения.
- **Локальный fallback:** нет домашних каталогов → пишем в `<модуль>\data\` и `<модуль>\log\` рядом с программой (создаём), не падаем.

## 2. Service Discovery — единый реестр из декларативных манифестов (SSOT)

По Kubernetes `Service`: клиент не хардкодит адреса. `Service` — абстракция над группой Pod'ов: **логический набор endpoints + политика доступа**. Набор определяется **selector по labels**; контроллер `Service` **непрерывно сканирует** совпадающие Pod'ы и обновляет `EndpointSlices` при каждом изменении набора («reconcile»). Клиент находит сервис по **стабильному имени** (`ClusterIP` — виртуальный IP; DNS вида `my-service.prod.svc.cluster.local`) или через API server по совпадающим `EndpointSlices` (cloud-native service discovery). Всё задаётся **декларативным манифестом** (YAML), а не ручной регистрацией. В доме аналог: `tool.json` = манифест, `id` = стабильное имя `Service`, сканер `tools\` = контроллер-reconcile, реестр = вычисляемые «EndpointSlices».

- **Единственный источник истины — `tool.json`** рядом с модулем. Реестр дома (`programs.json`, `api_tools.PROGRAMS`, HTTP `/api/subprograms`, `prog_host`) строится **сканированием** `tool.json` по дереву `tools\`, а не ручным списком в трёх местах (сейчас три списка расходятся — см. отчёт `REPORT_ARCH_BRIDGES`).
- **Идентификатор `id`** — стабильный ключ сервиса (аналог имени `Service`); `cwd`/пути — относительные от корня модуля, сканер сам считает абсолютные.
- **Поле `commands` обязательно:** массив `{name, summary, params}`, где `params` — **JSON Schema** (типы, `required`, `enum`, `default`, `additionalProperties:false`). `commands` **строго равен** `schema()` адаптера; расхождение в любую сторону = долг контракта.
- Гейт `bridge_check.py` обязан сверять `tool.json.commands` ↔ `build_api().schema()` в обе стороны.

### Минимальный `tool.json`
```json
{
  "id": "example",
  "class": "Р",
  "engine": "example.py",
  "gui": "example_gui.bat",
  "api_adapter": "example_api_adapter.py",
  "db": "db/example.db",
  "commands": [
    {"name": "status", "summary": "здоровье узла",
     "params": {"type": "object", "properties": {}, "additionalProperties": false}},
    {"name": "run", "summary": "операция",
     "params": {"type": "object",
       "properties": {"path": {"type": "string"}, "apply": {"type": "boolean", "default": false}},
       "required": ["path"], "additionalProperties": false}}
  ]
}
```

## 3. Унифицированный конверт сообщений (JSON-RPC 2.0 + Correlation ID)

Все 4 моста используют один конверт. **Точное соответствие спецификации JSON-RPC 2.0:**

| Дом (wire) | JSON-RPC 2.0 | Смысл |
|---|---|---|
| `cmd` | `method` | имя команды; при выходе на стандартный JSON-RPC сериализуется как `method` |
| `params` | `params` | Structured: **Object (by-name)** — рекомендуем; Array (by-position) допустим |
| `id` | `id` | String/Number/Null; сервер обязан вернуть то же значение (корреляция) |
| — | `jsonrpc: "2.0"` | обязателен, ровно `"2.0"` |
| `trace_id` | расширение | сквозная трассировка (OpenTelemetry), вне ядра JSON-RPC |

### Запрос
```json
{
  "jsonrpc": "2.0",
  "id": "req-42",
  "method": "run",
  "params": {"path": "D:/work/file.txt", "apply": true},
  "trace_id": "5b8aa5a2d2c872e8321cf37308d69df2",
  "idem_key": "run:file.txt:20261225T130000Z"
}
```
- `id` — корреляция запрос↔ответ. Без `id` запрос = **notification**, ответ НЕ возвращается.
- `trace_id` — 32 hex (W3C/OpenTelemetry Trace ID), генерируется один раз в точке входа (Chrome/PLM/CLI) и пробрасывается Агент → Писарь (`din`) → ядро → `home_log`.
- `idem_key` — обязателен для команд класса «Ж» (§5).

### Ответ — успех (ровно `result`, без `error`)
```json
{"jsonrpc": "2.0", "id": "req-42", "trace_id": "5b8aa5a2d2c872e8321cf37308d69df2",
 "result": {"done": 12, "skipped": 0}}
```
### Ответ — ошибка (ровно `error`, без `result`)
```json
{"jsonrpc": "2.0", "id": "req-42", "trace_id": "5b8aa5a2d2c872e8321cf37308d69df2",
 "error": {"code": -32602, "message": "Invalid params", "data": "path is required"}}
```
- **Инвариант спецификации:** в ответе присутствует **либо `result`, либо `error`, но не оба**; при ошибке `result` отсутствует, при успехе `error` отсутствует.
- **Error object:** `{code: int, message: string (кратко, одна фраза), data: любое JSON (детали, опционально)}`. В доме исторически писали `detail` — это **алиас** `data`; канон — `data`, `detail` принимается при разборе.
- **Коды:** `-32700` Parse error, `-32600` Invalid Request, `-32601` Method not found, `-32602` Invalid params, `-32603` Internal error; `-32000..-32099` — server error (резерв). `-32768..-32000` зарезервировано. Остальное — доменные коды.
- **Доменные коды:** `1001` needs `apply:true`, `1002` idem_key required, `1003` idem in-flight conflict, `1004` db unavailable.
- Сырой текст исключения в `message` не кладётся — только в `data`. Клиент не парсит `message`.

## 4. Стандартный сервисный интерфейс (IETF Health Check + Control Plane)

Формат — `application/health+json` (draft-inadarei-api-health-check-06). Обязательный корневой `status`; опциональные `version`, `releaseId`, `notes`, `output`, `checks`, `links`, `serviceId`, `description`.

Каждый модуль обязан поддерживать набор сервисных команд из **любого** канала:

| Команда | Назначение | Ответ `result` |
|---|---|---|
| `status` | профиль здоровья узла | `{status, version, releaseId, checks, output}` |
| `schema` | контракт команд | `{commands: [...]}` (равен `tool.json.commands`) |
| `settings_get` | чтение настроек | `{settings: {...}, version: N}` |
| `settings_set` | запись настроек (write, `apply`) | `{settings: {...}, version: N+1}` |
| `db_health` | проверка БД | `{db: "pass|warn|fail", path, size, integrity}` |
| `db_maintenance` | обслуживание БД (write, `apply`) | `{vacuum: "ok", backup: "<path>"}` |

### Значения `status` (по спецификации)
- `pass` (алиасы `ok`, `up`) — здоров; HTTP **2xx–3xx**.
- `warn` — здоров с замечаниями; HTTP **2xx–3xx**, детали в опциональных полях.
- `fail` (алиасы `error`, `down`) — нездоров; HTTP **4xx–5xx**.
- Сводный статус: `fail`, если критичный `checks.*` = `fail`; иначе `warn`, если есть `warn`; иначе `pass`.
- `output` — сырой текст ошибки для `fail`/`warn`; для `pass` **опускается**. Машина его не парсит.

### `checks` — объект «ключ → МАССИВ объектов» (важно: не одиночный объект)
Ключ — `{componentName}:{measurementName}` (например `db:responseTime`). Элемент массива:
`{componentId, componentType (component|datastore|system), observedValue, observedUnit, status, affectedEndpoints, time (ISO8601), output, links}`. Однонодовый компонент — массив из одного элемента.

```json
{
  "status": "warn",
  "version": "V3",
  "releaseId": "3.0.1",
  "output": "llm_router 11510 not listening",
  "checks": {
    "db:integrity":   [{"componentType": "datastore", "status": "pass"}],
    "storage:free":   [{"componentType": "system", "observedValue": 10240, "observedUnit": "MiB", "status": "pass"}],
    "llm_router:port":[{"componentType": "component", "status": "warn", "output": "11510 closed"}]
  }
}
```
Пульт/PLM за 1 секунду получает «жив ли узел и его БД» одним `status` / `GET /health`.

## 5. Потокобезопасная идемпотентность (Stripe Idempotency Pattern)

По Stripe: клиент генерирует ключ; сервер узнаёт по нему повтор и возвращает **сохранённый** ответ первого запроса.

- **`idem_key` обязателен** для команд класса «Ж» (меняют файлы/БД). Нет ключа → `error.code = 1002` до ядра.
- **Формат ключа:** строка ≤ **255** символов; рекомендуем V4 UUID или случайную строку с достаточной энтропией. **Не использовать** чувствительные данные (email, персональные id) как ключ.
- **Только пишущие запросы** (у Stripe — `POST`); на чтении (`GET`/`DELETE`) ключ не нужен — они идемпотентны по определению.
- **Состояния:** `in_flight` → `done` | `failed`. Повтор с тем же ключом:
  - `in_flight` → `1003` (не запускать второй раз, не читать грязный кэш);
  - `done` → вернуть **сохранённый** прежний ответ (Stripe сохраняет status code + body первого запроса, включая `500`), без повторного исполнения;
  - `failed` → вернуть сохранённую ошибку (retry — только осознанно, не молча).
- **Сверка параметров:** если повтор приходит с тем же ключом, но другими `params` — ошибка (Stripe: конфликт), а не «тихо новое исполнение».
- **TTL:** ключ живёт ~24 ч (Stripe удаляет старые; повтор после удаления = новый запрос). Дом: `IDEM_TTL=86400`.
- **Блокировка:** и lookup, и store карты `idem` — строго под `threading.Lock` (не только `send()`). Карта — `{idem_key: {state, params_hash, result, error, start, end}}`.
- **Атомарная запись результата:** `tmp + os.replace` (и файлов состояния, и `settings.json`).

```python
def idem_guard(self, key, params, fn):
    h = hash_params(params)
    with self._lock:                       # и lookup, и store — под Lock
        st = self._idem.get(key)
        if st and st.get("params_hash") != h:
            return err(1003, "idem params mismatch")
        if st and st["state"] == "in_flight":
            return err(1003, "idem in-flight conflict")
        if st and st["state"] == "done":
            return st["result"]            # повтор не исполняет
        self._idem[key] = {"state": "in_flight", "params_hash": h}
    try:
        res = fn()
        with self._lock:
            self._idem[key] = {"state": "done", "params_hash": h, "result": res}
        return res
    except Exception as e:
        with self._lock:
            self._idem[key] = {"state": "failed", "params_hash": h, "error": str(e)}
        raise
```

## 6. Чистый Писарь (`din`/`dout`) — жизненный цикл файлов очереди

- **Клиент (`api_tools.py` и любой вызывающий) НЕ удаляет ответы из `api\out`.** Прочитал ответ — ушёл. Удаление/ротация `out` и чистка зависших `in` — только внутри каркаса модуля (Писарь): `_rotate_out()`, `_purge_stale_in()`, `_unlink` входящего после обработки.
- `api\out\_api_journal.log` не трогает никто, кроме каркаса (авторотация).
- Один поллер на одну `api\in` — два поллера (движок + отдельный `*_api.bat`) запрещены.

## 7. Сквозная трассировка (OpenTelemetry Trace Context)

- Один `trace_id` (32 hex) на весь путь запроса; каждый узел при желании добавляет `span_id` (16 hex) и `parent_id`. Span'ы вложены: дочерний делит `trace_id` родителя.
- **Context propagation** — ключ распределённой трассировки: `trace_id` передаётся вместе с сообщением (в конверте п.3 и в поле журнала), а не вычисляется заново на каждом мосте.
- Цепочка дома: клик Chrome/PLM → `trace_id` → Агент → Писарь (`din`) → ядро модуля → `home_log` (строка журнала содержит `trace_id`). По одному ID в журнале видна вся цепочка между 4 процессами.
- `span_kind`: `client` (исходящий), `server` (входящий), `internal` (внутри процесса); `span_status`: `Unset|Error|Ok`.

## 8. Сводка «старое → эталон V3» для выравнивания

| Старое (разнобой) | Эталон V3 |
|---|---|
| `{"ok": true}` / `{"status": "done"}` / сырой текст | `{jsonrpc,id,result|error,trace_id}`; `ok` — вычисляемый булев итог |
| поле `command` + `args` | `cmd` (≡ `method`) + `params` (Object по JSON Schema) |
| результат и ошибка вместе | ровно одно из `result`/`error` |
| `error.detail` без спецификации | `error{code,message,data}`; `detail` — алиас `data` |
| write без гейта | `read=False` требует `"apply": true` |
| нет ключа идемпотентности | `idem_key` (≤255, V4 UUID) + `in_flight/done/failed` под `Lock` + TTL 24ч |
| `self._idem` без `Lock` | мутации карты `idem` только под `threading.Lock` |
| ручные списки программ в 3 местах | авто-скан `tool.json` (SSOT) |
| клиент чистит `api\out` | чистит только каркас (Писарь) |
| нет сервисных ручек | `status/schema/settings_get/settings_set/db_health/db_maintenance` |
| health как одиночный объект | `checks` — массивы объектов (IETF), HTTP-код по `status` |
| нет сквозного ID | `trace_id` от точки входа до `home_log` |
