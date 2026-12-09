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

## КАРТА СКИЛЛОВ НАПРАВЛЕНИЯ

| Подпапка | Файл | Что внутри |
|---|---|---|
| `ollama\` | `SKILL_ollama_index.md` (**critical**) | Раннер Ollama: запуск, окна контекста, ресурсы |
| `ollama\` | `SKILL_ollama_vram_orphan_runners.md` | Осиротевшие VRAM-раннеры |
| `ollama\` | `SKILL_llm_answer_measurement.md` | Замер ответа модели |
| `ollama\` | `SKILL_answer_vs_thinking.md` | Ответ vs цепочка размышлений |
| `ollama\` | `SKILL_num_predict_for_reasoning_models.md` | `num_predict` для reasoning-моделей |
| `ollama\` | `SKILL_model_size_and_arch_selection.md` | Выбор размера/архитектуры модели |
| `strata\` | `SKILL_strata_index.md` (**critical**) | Сервер Strata (Qwen3.8, порт 18500, ключ sk-strata, лимиты §7) |
| `strata\` | `SKILL_strata_revive.md` | Реанимация Strata после перезагрузки |
| `router\` | (резерв) | Шлюз `llm_router` (порт 11510, автопереключение, Mutual Exclusion VRAM) — программа `D:\AI\tools\llm_router\` |

## СВЯЗЬ СО СТАРЫМИ ПУТЯМИ

`OLAMA\SKILL_ollama_index.md`, `Strata\SKILL_strata_index.md` и др. — однострочные указатели (п.7) на этот узел.
