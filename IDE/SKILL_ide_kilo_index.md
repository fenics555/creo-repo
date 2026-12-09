---
name: ide-kilo-index
system: IDE
description: Use when: работа в Kilo Code — мост к закону (AGENTS.md), карта скиллов, отличия от Cline, адаптеры среды, где что искать. Симметричен IDE\SKILL_ide_cline_index.md.
when: kilo code, кило, kilo, agеnts.md, мост к закону, отличие от cline, адаптер среды, .kilo, правила kilo, инструкции kilo
priority: high
date: 09.12.2026
---

# НАПРАВЛЕНИЕ KILO CODE — вход

**Что здесь.** Как Kilo Code (VS Code / CLI) видит закон дома и скиллы. Симметрично `IDE\SKILL_ide_cline_index.md`.

## ГЛАВНЫЕ ФАКТЫ

- Kilo Code **не читает** `.clinerules` автоматически (это формат Cline). Мост — `AGENTS.md`.
- **Два моста:** `D:\AI\AGENTS.md` (открыт `D:\AI`) и `D:\AI\repo\AGENTS.md` (открыт `D:\AI\repo`); оба ссылаются на единый закон `.clinerules`.
- Правило-мост: `D:\AI\.kilo\rules\home-law.md`.
- Карта скиллов — общая: `D:\AI\repo\SKILL_index.md`.
- Команды/агенты Kilo: `D:\AI\.kilo\command\*.md`, `D:\AI\.kilo\agent\*.md`, `kilo.json`.

## КАРТА

| Файл | Что внутри |
|---|---|
| `D:\AI\AGENTS.md` | Мост Kilo → закон (корень дома) |
| `D:\AI\repo\AGENTS.md` | Мост Kilo → закон (репозиторий скиллов) |
| `D:\AI\.kilo\rules\home-law.md` | Правило-мост для Kilo Code |
| `..\SKILL_ide_local_agent_cline.md` | Режимы/лимиты/REVIVE (общие для сред) |
| `..\SKILL_ide_noga_health.md` | Здоровье ноги, футер, пороги окна |

## СВЯЗЬ СО СТЕНДОМ

Закон един — `.clinerules`. Kilo-специфика живёт только в мостах (`AGENTS.md`, `.kilo\rules\`), не дублирует закон (§0).
