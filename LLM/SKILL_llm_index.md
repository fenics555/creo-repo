---
name: llm-index
system: LLM
description: Use when: работа с локальными моделями — Ollama-раннер, сервер Strata, шлюз llm_router, выбор/запуск модели, VRAM, замер ответа, реанимация Strata. Единый вход направления LLM (бывшие OLAMA\ и Strata\).
when: ollama, оллма, ollama_index, strata, страта, llm_router, шлюз моделей, порт 18500, выбор модели, запуск модели, vram, ответ vs размышления, downshift, реанимация strata, локальная модель
priority: critical
date: 09.12.2026
---

# НАПРАВЛЕНИЕ LLM — вход (единый узел)

**Что здесь.** Всё о локальных языковых моделях дома: раннер Ollama, сервер Strata, шлюз `llm_router`.
Объединяет прежние разрозненные папки `OLAMA\` и `Strata\` (Волна 1 реорганизации, 09.12.2026).

## КАРТА СКИЛЛОВ НАПРАВЛЕНИЯ (плоская структура)

| Файл | Что внутри |
|---|---|
| `SKILL_llm_ollama_index.md` (**critical**) | Раннер Ollama: запуск, окна контекста, ресурсы |
| `SKILL_llm_ollama_vram_orphan_runners.md` | Осиротевшие VRAM-раннеры |
| `SKILL_llm_ollama_answer_measurement.md` | Замер ответа модели |
| `SKILL_llm_ollama_answer_vs_thinking.md` | Ответ vs цепочка размышлений |
| `SKILL_llm_ollama_num_predict_for_reasoning_models.md` | `num_predict` для reasoning-моделей |
| `SKILL_llm_ollama_model_size_and_arch_selection.md` | Выбор размера/архитектуры модели |
| `SKILL_llm_strata_index.md` (**critical**) | Сервер Strata (Qwen3.8, порт 18500, ключ sk-strata, лимиты §7) |
| `SKILL_llm_strata_revive.md` | Реанимация Strata после перезагрузки |
| `SKILL_llm_router_*.md` (резерв) | Шлюз `llm_router` (порт 11510, автопереключение, Mutual Exclusion VRAM) — программа `D:\AI\tools\llm_router\` |

## СВЯЗЬ СО СТАРЫМИ ПУТЯМИ

Папки `OLAMA\` и `Strata\` ликвидированы (Волна 2, 09.12.2026); все ссылки ведут сюда напрямую.

