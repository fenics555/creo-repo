# AGENTS.md — мост Kilo Code для D:\AI\repo (скиллы дома)

> **Только указатель. Закон не дублируется** (`.clinerules` §0).

**Живой закон дома: `D:\AI\.clinerules`** — прочитать первым (обязателен для всех моделей).
**Эта папка (`D:\AI\repo`) — хранилище скиллов дома.**

| Что | Где (внутри этого репозитория) |
|---|---|
| Карта скиллов (что искать) | `SKILL_index.md` |
| Разведка перед чтением | `CORE\SKILL_core_recon.md` |
| Правила правки файлов/команд | `CORE\SKILL_core_edit_gotchas.md` (§0 — маршрут) |
| Анти-галлюцинации (факт = свежая цитата) | `CORE\SKILL_core_anti_hallucination.md` |
| Здоровье ноги / эстафета | `IDE\SKILL_ide_noga_health.md`, `IDE\SKILL_ide_handover.md` |
| Крахи | `crash\SKILL_crash_index.md` |
| Домены | `Creo\`, `CORE\`, `Prog\`, `LLM\`, `PDF\`, `Powershell\`, `agents\`, `IDE\` |

Правила чтения/правки — в законе (`.clinerules`, §КРАСНЫЕ ЛИНИИ). Здесь не пересказываются.
Путь к скиллу **не гадать** — искать по `SKILL_index.md`.

## Адаптеры среды (паттерн дома)

Дом держит ОТДЕЛЬНЫЙ адаптер на каждую среду — «в адаптерах живёт только дельта, закон один»:

| Среда | Адаптер |
|---|---|
| Cline | `D:\AI\.clinerules` (авто) |
| Автономный Агент (Python) | `D:\AI\repo\MANIFEST.md`, `D:\AI\repo\AGENT_index.md` |
| **Kilo Code** | **этот файл (`AGENTS.md`)** + `D:\AI\AGENTS.md` |

Kilo Code читает `AGENTS.md` в корне открытой папки. Если открыт `D:\AI\repo` — работает этот файл;
если открыт `D:\AI` — работает `D:\AI\AGENTS.md`. Оба ссылаются на один закон — `.clinerules`.

*Создан 30.11.2026.*


LAW_SHA256: 989F62B16392B7FAF14472122B000EEF710DBA6B65BF46E34AC4877685337C0C
