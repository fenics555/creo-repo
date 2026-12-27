---
name: index
system: общее
description: Карта всех скиллов репо по доменам: что где лежит и куда смотреть
when: навигация, где что, карта скиллов, список скиллов, какой скилл, домены
priority: critical
date: 30.11.2026
---

# КАРТА СКИЛЛОВ РЕПО (D:\AI\repo)
Один скилл = одна зона знания. Домены не дублируют друг друга. Ищи нужный раздел поиском (`Select-String`), не читай карту целиком без необходимости.

## ОПРЕДЕЛЕНИЕ ТЕРМИНА
**СКИЛЛ** (в этом доме) = **файл с именем `SKILL_*.md`** внутри репо (без папок `backup/`).
- «Сколько скиллов» = считать `SKILL_*.md` на диске (не по тексту этой карты).
- «Скиллы направления X» = `SKILL_*.md` внутри каталога направления X.

---

## БЫСТРАЯ МАРШРУТИЗАЦИЯ (КРИТИЧЕСКИЕ ПРАВИЛА)
- **Правка файлов и команд (ВСЕГДА перед правкой):** `CORE\SKILL_core_edit_gotchas.md` — **critical** (нарезан F-3: main 9961 B / 141 строк + `CORE\references\` 3 ref), обходы граблей: BOM, EOL/CRLF, кириллица в `.ps1`, `old_text`, лимит 5 КБ, кавычки, `;`, таймауты. **§0 — маршрут перед правкой (разведка → выбор метода).** §35 — грабли логики вьювера: мировые vs локальные вершины, Paeth-фильтр, косой эталон, `node --check` не парит embedded-JS.
- **Разведка перед чтением (ВСЕГДА перед чтением файла/папки):** `CORE\SKILL_core_recon.md` — **critical**, сначала «сколько» (размер в байтах/строки; по папке — число детей и глубина), потом точечное чтение; против «уперся в лимит → петля».
- **Параллельные ноги (ВСЕГДА перед git):** `CORE\SKILL_core_parallel_legs.md` — **critical**, закон общих репозиториев `D:\AI\repo` и `D:\AI\tools`: коммит только с pathspec, чужой staged и rebase не трогать.
- **Анти-галлюцинации (ДО утверждений о фактах/путях):** `CORE\SKILL_core_anti_hallucination.md` — **critical**, уровни ФАКТ / ПРЕДПОЛОЖЕНИЕ / НЕТ ДАННЫХ, запрет имитации проверки, презумпция существования.
- **Культура файлов и адресов дома:** `CORE\CULTURE_files.md` — адреса логов, отчетов, урны (`D:\AI\tmp\log\urn\<исполнитель>\`), запрет выгрузки БД в GitHub, синхронизация `.clinerules`.
- **Сторож и INBOX:** `CORE\SKILL_core_watchdog_inbox.md` — **critical**, один владелец `loop_watch.lock`, снятие старых дублей PID, `[СТОП]` ≠ `КРАХ`, архив `INBOX.md` в `log\urn\cline\` перед очисткой.
- **Журнал и диагностика:** `CORE\SKILL_core_home_log_and_diag.md` — **high**, `home_log.py` (SYS/BRIDGE/PLM/LLM, `err_kind`, маскировка `?api_key=`, `atexit`, `.write.lock`), `diag_report.py` (публичный `/status` вместо `/api/health` без токена), `retention.json` `utf-8-sig` без BOM.
- **Выживание в Cline / VS Code:** `IDE\SKILL_ide_local_agent_cline.md` — **critical**, режимы §2 (ПОШАГОВО / АВТОНОМНО / ДИСПЕТЧЕР), микро-субагенты (Библиотекарь, Разведчик, Арбитр, Тестировщик), ветка Solo-Chunked, замер окна — `IDE\SKILL_ide_window_measure.md`, чек-лист перед ходом, протокол REVIVE; механизм подгрузки правил/скиллов — `IDE\SKILL_ide_cline_context_mechanism.md` (main 10150 B / 101 строк (.Count), нарезан F-3 проход 11: 8 ref в `IDE\references\`). Старые пути — однострочные указатели (п.7).
- **Подсмотр/аудит хода ноги Cline (`IDE\`):** `IDE\SKILL_ide_cline_session_audit.md` — чтение пошаговой истории другой сессии (`messages.json`), поиск сессии по модели, разбор шагов, ловля петель/угадываний/несоблюдения правил.
- **Оркестрация субагентов (дом `IDE\`):** `IDE\SKILL_ide_subagent_orchestration.md` — **critical**, предполётный аудит перед `spawn_agent` (модель субагента, скилл движка, замер объёма счётчиком), бюджет окна субагента `SUBAGENT_TARGET_CTX=150000`, строгая очередь (1 за ход на локальной модели; параллельно — облако/слово владельца), входная пачка 150–200 vs выход ≤100 строк, накопительный файл, алгоритм при пустом `task_result`.
- **Здоровье ноги (самопередача):** `IDE\SKILL_ide_noga_health.md` — **critical**, шкала окна от `MAX_CTX` (§2.1: 45/70/80%, зоны ЗЕЛЁНАЯ/ЖЁЛТАЯ/ОРАНЖЕВАЯ/КРАСНАЯ), страховочные пороги вызовов (40 / 55 / 70), три признака деградации, учёт сжатий, футер `[НОГА: ...]`.
- **План и Эстафета (дорожная карта и передача смены):** `IDE\SKILL_ide_handover.md` (main 3024 B / 29 строк, нарезан F-3 проход 7: 3 ref в `IDE\references\` — 4311/14838/12419 B) — **critical**, триггеры `ПЛАН` / `СДЕЛАЙ ПЛАН` и `ЭСТАФЕТА` / `передай ногу`; адреса `D:\AI\ЭСТАФЕТЫ\PLAN_<ТЕМА>.md` и `ESTAFETA_<ТЕМА>.md`, обязательный состав из 11 пунктов; передача всех открытий и предложений по скиллам — §3 п.5 и §5 (БРАК при отсутствии).
- **Стартовый промпт для новой ноги:** `IDE\SKILL_ide_start_prompt.md` — **critical**, сборка самодостаточного промпта (7 блоков, шаблон, анти-паттерны); НЕ путать с эстафетой.
- **Kilo Code — индекс направления:** `IDE\SKILL_ide_kilo_index.md` — мост к закону (`AGENTS.md`), `.kilo`, отличия от Cline.
- **Замер окна ноги (единая точка IDE):** `IDE\SKILL_ide_window_measure.md` — high, Cline: `.cline\sessions` + `globalState.json`; Kilo Code: `kilo.db` mode=ro `step-finish`; пороги — дом `IDE\SKILL_ide_noga_health.md` §2.1.
- **Kilo Code ↔ браузерный чат:** `IDE\SKILL_ide_chrome_bridge.md` — high, chrome_kilo_bridge: Chrome v158 (порт 9222 только через junction/отдельный профиль), пульт 11520/11521, React native value-setter + input/change + пост-фактум, платформенные селекторы + анти-стриминг чтения, Gemini заблокирован (не использовать), чистый текст без `[BRIDGE:]`, анти-футер guard, привязка окна к `bridge_session.json` (`time_created DESC`), четыре моста Закона №7, приёмка Этапа 7 (`home_log.py --gate`). **Маршрут:** «консилиум», «обсуди/поспорь с внешним ИИ (DeepSeek/Qwen/…)», «дискуссия/полемика/дебаты по раундам», «браузерный чат», «мост» → этот скилл (решётка авторитета и три замка, §5–§6); голые «диалог/общение» — не триггер; «кросс-консилиум / обмен отчётами / дебаты моделей / Qwen4-Max» → §2.3. Живой протокол батла и лимит вложений — §2.2; механизмы вложений по платформам — §2.5; рабочий цикл — §2.4.
- **Внешний архитектор Gemini (системный контекст окна):** `IDE\SKILL_ide_gemini_architect.md` — **critical**, базовый закон для нового окна Gemini (роль Архитектора/Стратега дома `D:\AI\`, обязательная разведка до правок, дебаты перед `.clinerules`, масштаб «одна нога vs субагенты», формат промптов для Kilo Code); исключён из порога oversize 10 КБ в `skills_check.py` (для внешнего окна Gemini).
- **Крахи и сбои:** `crash\SKILL_crash_constitution.md` (закон, шаблоны экземпляра и передачи) + `crash\SKILL_crash_index.md` (список всех крах-скиллов по группам). **Канон имени крах-скилла (09.12.2026):** `SKILL_crash_<симптом>.md`; проверка `D:\AI\tools\agent\dev\skills_check.py` для `crash\` — по этому шаблону (поля `executor`/`ОШИБКА` — рекомендательные).
- **Подсчет файлов и строк:** `Prog\SKILL_prog_count_files_template.md` — **critical**, счет только программным счетчиком с диска.
- **Закон шары `Z:` (PLM Reader):** `Powershell\SKILL_powershell_plm_reader_sync.md` — **critical**, шару `Z:\PTC\CREO-START\plm_reader` агенты не трогают ни в каком виде.
- **Локальный сервер Strata (модели Qwen3.8, порт 18500, ключ sk-strata, подключение Kilo/Cline):** `LLM\SKILL_llm_strata_index.md` — **critical**, где взять актуальный ключ, как поднять субагентов, что изучить для автоподгрузки/смены моделей «как Ollama», лимиты CPU/GPU и приоритет (`§7`: pool-workers, vram-reserve, профиль work, BelowNormal).
- **Реанимация Strata (после перезагрузки):** `LLM\SKILL_llm_strata_revive.md`
- **Единый вход LLM (Ollama + Strata + router):** `LLM\SKILL_llm_index.md` — **critical**

| - **Общие грабли:** `CORE\SKILL_core_grabli_general.md` (main 8231 B / 144 строк, нарезан F-3 проход 8: дословные TOC-строки и указатели — 4 ref в `CORE\references\` — 5304/4653/3011/9901 B; тела — `CHRONICLE.md`) |
| - **Грабли СТЕНДА (журнал ошибок стенда):** `D:\AI\tools\agent_settings\ГРАБЛИ\ГРАБЛИ.md` (свой git-репо) |
| - **Грабли PLM:** `Creo\PLM\SKILL_creo_plm_grabli.md` (main 7283 B / 118 строк (.Count), нарезан F-3 проход 9: дословные TOC-строки и указатели — 3 ref в `Creo\PLM\references\` — 4771/7375/6502 B; тела — `CHRONICLE.md`) |
| - **Грабли Creo:** `Creo\SKILL_creo_grabli.md` (main 8694 B / 141 строк, нарезан F-3 проход 8: дословные TOC-строки и указатели — 4 ref в `Creo\references\` — 5283/5968/8723/3239 B; тела — `CHRONICLE.md`) |

---

### 1. Creo (CAD-система, API, чтение файлов, стандарты)
**Главный вход направления:** `Creo\SKILL_creo_index.md`
Управление Creo — указатель: `Creo\SKILL_creo_index.md` §«Главное открытие» (прямые каналы `pfc*`/J-Link; CREOSON = обёртка над JLINK, поднимается по требованию). Дом — там.

Подразделы `Creo\` (в каждом есть свой `_INDEX.md`):
| - **PLM Core & Archives:** `Creo\PLM\SKILL_creo_plm_core.md` (main 4392 B / 36 строк, нарезан F-3 проход 3: 4 ref в `Creo\PLM\references\` — 10100/10608/24006/16842 B; §26 — единый дом `allowed_roots`, гейт `network_blocked`; §27 — Река/Цветок-Роза вкладки PLM; §23 — статус `plm_toolwin`), `Creo\PLM\SKILL_creo_plm_archives.md` |
- **`API\`:** `SKILL_creo_creojs_api.md` (Creo.JS / `pfc*`), `SKILL_creo_api_ecosystem.md` (каналы API: OTK, JLINK, VB, Web.Link, CREOSON), справочник по справке CREO13 (вписано 15.12.2026): `SKILL_creo_api_overview_help.md` — **critical**; справочник Common Files (Этап 5, 15.12.2026): `SKILL_creo_sdk_examples_common_files.md`, `SKILL_creo_jlink_raster_render.md` (main 5593 B / 40 строк, нарезан F-3 проход 6: 4 ref в `Creo\API\references\` — 3393/6287/14706/16680 B; рендер/растр через J-Link: чего нет в API — PNG, альфа, DPI > 600, фон; DisplayStyle, датумы, PDF из чертежа) — **critical**. Смежная тема (API **программ дома**) — `CORE\SKILL_core_api.md`.
- **`DOCS\`:** `SKILL_creo_docs_map.md` (карта документации, хелпов и PDF в установке Creo) — **high**; справочник по справке CREO13 (вписано 15.12.2026): `SKILL_creo_dtl_options_help.md`.
- **`CREOSON\`:** `SKILL_creo_creoson_workflow.md`, `SKILL_creo_creoson_complete.md`, `SKILL_creo_creoson_sessions_workdirs.md` (main 4894 B / 52 строк (.Count), нарезан F-3 проход 10: 4 ref в `Creo\CREOSON\references\` — 3524/3798/5059/10593 B), `SKILL_creo_commands.md`, `SKILL_creo_creoson_write_rules.md`, `SKILL_creo_creoson_rename_mechanism.md`, `SKILL_creo_creoson_probe_method.md`, `SKILL_creo_creoson_routine.md`, `SKILL_creo_creoson_pfc_map.md` — **critical**.
- **`COPY\`:** `SKILL_creo_copy_assembly_project.md` (умная копия проекта со спутниками и семействами), `SKILL_creo_copy_rename.md` — **critical**.
- **`READ\` (чтение и правка файлов «в лоб» без Creo):** `SKILL_creo_raw_reader.md` (main 4678 B / 53 строк (.Count), нарезан F-3 проход 10: 4 ref в `Creo\READ\references\` — 3904/6035/8244/5092 B), `SKILL_creo_file_format.md` (анатомия `#UGC_TOC`), `SKILL_creo_read_core.md` (main 4554 B / 35 строк, нарезан F-3 проход 7: 4 ref в `Creo\READ\references\` — 9211/7234/10218/6466 B), `SKILL_creo_read_part.md`, `SKILL_creo_read_asm.md`, `SKILL_creo_read_asm_bom.md`, `SKILL_creo_read_drw.md`, `SKILL_creo_read_family.md`, `SKILL_creo_read_feat.md`, `SKILL_creo_read_feature_types.md`, `SKILL_creo_read_mass_double.md`, `SKILL_creo_read_mfg.md`, `SKILL_creo_read_roles.md`, `SKILL_creo_write_raw.md`, `SKILL_creo_new_file.md`; вписано по факту диска 10.12.2026: `SKILL_creo_asm_mfg.md`, `SKILL_creo_bodies_materials.md`, `SKILL_creo_feattype_dict.md`, `SKILL_creo_fields_ru.md`, `SKILL_creo_geom_extraction.md`, `SKILL_creo_meta_records.md`, `SKILL_creo_not_parsed.md`, `SKILL_creo_protocol_decoder.md`, `SKILL_creo_raw_extraction.md`, `SKILL_creo_read_relations_family.md`, `SKILL_creo_scan_scheme.md`, `SKILL_creo_structural_recon.md`, `SKILL_creo_toc_map.md`, `SKILL_creo_toc_navigation.md`, `SKILL_creo_uniqueness.md`, `SKILL_creo_reverse_engineering_knowledge.md`, `SKILL_creo_dim_nominal.md`, `SKILL_creo_internal_props.md`, `SKILL_creo_mass_prop.md`, `SKILL_creo_read_asm_matrix.md`, `SKILL_creo_recovery_passport.md`, `SKILL_creo_scanner_engine.md`.
- **`STANDARDS\`:** `SKILL_creo_company.md`, `SKILL_creo_company_config.md` (автогенерируемый паспорт), `SKILL_creo_naming_spec.md`, `SKILL_creo_drawings_eskd.md`, `SKILL_creo_templates.md` (`TPL_SOURCE`), `SKILL_creo_model_nature.md` (деталь / сборка / производство `ПАРТИЯ`), `SKILL_creo_parameters.md`, `SKILL_creo_parameters_guide.md`, `SKILL_creo_reference_limits.md`, `SKILL_creo_cards.md`, `SKILL_creo_cards_audit_2026-10-21.md` (аудит карт, вписан 10.12.2026), `SKILL_creo_material_parameters.md` (main 10159 B / 123 строк, нарезан F-3: справочные таблицы — 4 ref в `Creo\STANDARDS\references\`), `SKILL_creo_material_designation.md` (main 7458 B / 52 строк, нарезан F-3 проход 3: 4 ref в `Creo\STANDARDS\references\` — 5902/5136/16326/21163 B), `SKILL_creo_crosshatch_material_link.md`; справочники по справке CREO13 (вписано 15.12.2026): `SKILL_creo_drawing_repeat_region_help.md` (Repeat Region/спецификации), `SKILL_creo_drawing_symbols_gtol_help.md` (символы/шероховатость/GTOL/ЕСКД-линия резания) и `SKILL_creo_modelcheck_common_files.md` (ModelCHECK Common Files + таблицы посадок ISO tol_tables) — вписано 15.12.2026.
- **`RELATIONS\`:** `SKILL_creo_relations.md`, `SKILL_creo_relations_constitution.md`, `SKILL_creo_relations_basics.md`, `SKILL_creo_relations_examples.md`, `SKILL_creo_curves_from_equation.md`, `SKILL_creo_curves_examples.md`, `SKILL_creo_spring_compression_generator.md`, `SKILL_creo_spring_tension_master.md` — **critical**; справочники по справке CREO13 (вписано 15.12.2026): `SKILL_creo_relations_reference_help.md`, `SKILL_creo_relations_system_parameters_help.md`, `SKILL_creo_relations_family_table_help.md`, `SKILL_creo_relations_pro_program_help.md`.
- **`TOOLS\`:** справочники по справке CREO13 (вписано 15.12.2026): `SKILL_creo_config_pro_help.md` (config.pro — файлы, опции, экспорт), `SKILL_creo_mapkey_help.md` (mapkey) и `SKILL_creo_common_files_map.md` (карта 39 подпапок Common Files) — вписано 15.12.2026.
- **`LIT\` (литье в Relations):** `SKILL_creo_lit_analysis_patterns.md`, `SKILL_creo_lit_troubleshooting.md`, `SKILL_creo_lit_hts_aws.md`, `SKILL_creo_lit_hts_china.md`, `SKILL_creo_lit_hts_en.md`, `SKILL_creo_lit_hts_turkey.md`, `SKILL_creo_lit_hts_patents_summary_ru.md`.
- **`DAVYDOVKA\`:** `SKILL_creo_davydovka_creoson_map.md` (карта моста Давыдовка ↔ CREOSON).
- **`INFRA\`:** `SKILL_creo_creostart_fleet.md`, `SKILL_creo_object_creoson_tests-01_asm.md`, `SKILL_creo_z_drive.md`.
- **`MFG\` (Creo Manufacturing / NC):** `SKILL_CREO_MFG_feeds_speeds.md` (штатный авторасчёт n/F из Vc·fz·z, `TOOL_ROUGH/FINISH_*`), `SKILL_CREO_MFG_relations_templates.md` (Relations шага, Process Table, шаблоны), `SKILL_CREO_MFG_tooling_holders.md` (`.tpm`, 3D-модели, патроны, единицы), `SKILL_CREO_MFG_post_vericut.md` (`uncx01`, `ncpost_type`, VERICUT), `SKILL_CREO_MFG_grabli.md` (коллизии пресетов) — вписано по факту 14.12.2026.
- **Корень `Creo\`:** `CREO_MAP.md`, `SKILLS_MAP.md`, `SKILL_creo_index.md`, `SKILL_creo_grabli.md`, `README_jlink_direct.md`, (архивы склада `\\Backup\Public\АРХИВЫ`). Перенесены: `SKILL_creo_jlink_direct.md`→`API\` (нарезан F-3 проход 5: main 5611 B / 39 строк, 4 ref в `Creo\API\references\` — 5215/11757/16151/9607 B), `SKILL_creo_directions_mfg_gdt.md`/`SKILL_creo_mfg_parameter_blocks.md`/`SKILL_creo_parameter_graph_navigation.md`/`SKILL_creo_materials_creo_detailed.md`→`STANDARDS\`, `SKILL_creo_bit_level_anatomy.md`/`SKILL_creo_dependency_graph.md`/`SKILL_creo_entity_role_identification.md`/`SKILL_creo_reverse_engineering_toolkit.md`→`READ\`, `SKILL_creo_plmreader.md`→`PLM\` (дом: настройки/блоки UI 17.12.2026 §6.6, песочница тестов §6.9); main 5357 B / 39 строк, нарезан F-3 проход 4: 4 ref в `Creo\PLM\references\` — 4170/7244/16894/20001 B.

---

### 2. Python / Программирование (Папка Prog\ и команды)
Вход направления = эта секция.
- `Prog\SKILL_prog_python_standard.md` (стандарт расчетных скриптов: блоки, суффиксы единиц, аудит A1-A15) — **critical**.
- `Prog\SKILL_prog_python_fileexchange.md` (системный Python: файловый обмен между процессами — гонки писателя/читателя, атомарная запись `tmp`+`os.replace`, захват команды, карантин, poll vs события ОС; правило+граница+замер) — **high**.
- `Prog\SKILL_prog_tool_template.md` (шаблон инструмента дома: три руки CLI/GUI/визард, лог, настройки, README) — **critical**.
- `Prog\SKILL_prog_archive_hub.md` (умный архив дома: дедуп по SHA-256, манифест, GFS, verify, restore только в PROBA, gc только по слову) — **high**; триггеры: архивировать, бэкап, снять снимок, восстановить, контрольные суммы.
- `Python\SKILL_python_hidden_run.md` (стандарт тихого запуска: `start "" pythonw.exe`, UAC без окна cmd.exe, `CREATE_NO_WINDOW` в subprocess; самопроверка по 27 папкам — `checks.py:105–110`) — **critical**.
- `Prog\SKILL_prog_test_first_rule.md` (правило проверки на сыром ответе перед внедрением) — **critical**.
- `Prog\SKILL_prog_settings_audit.md` (аудит настроек: куда пишет и откуда читает программа) — **critical**.
- `Prog\SKILL_prog_tool_routing.md` (маршрутизация инструментов по намерениям) — **critical**.
- `Prog\SKILL_prog_count_files_template.md` (шаблон подсчета файлов/строк счетчиком) — **critical**.
- `Prog\SKILL_prog_agent_memory.md` (управление состоянием и памятью).
- `Prog\SKILL_prog_automated_validation.md` — **critical**, линтеры и автоматические гейты + **Этап 7 «Живая приёмка»** (живой инстанс, `N/N` UI-кнопок через Playwright, сквозной прогон CLI/API/HTTP/UI с негативными сценариями, гейт `home_log --gate --since --program`, `console.error == 0`, запрет сдачи при `errors >= 1`) — триггеры: **приёмка / тестирование программы / сдача владельцу / итоговый отчёт / живая проверка**.
- `Prog\SKILL_prog_code_parsing.md` (разбор кода через AST, без regex).
- `Prog\SKILL_prog_cursor_rules_format.md` (форматы правил IDE).
- `Prog\SKILL_prog_diff_and_apply.md` (применение патчей и диффов).
- `Prog\SKILL_prog_repo_mapping.md` (карта структуры репозитория).
- `Prog\SKILL_prog_unit_testing.md` (юнит-тесты на изолированных копиях).
- `Prog\SKILL_prog_calc_script_architecture.md` (архитектура расчетных скриптов).
- `Prog\SKILL_prog_agent_web_ui.md` — **high**, веб-витрина Агента v16: `api()` 401→`authExpired`,
  Master-Detail, визуальный редактор `settings.json`, `/plm/` ↔ `/`, `plm_chat_context`.
- `Prog\SKILL_prog_plm_nav.md` — **high**, PLM Navigator P0–P2: `/api/plm/*`, локальная БД vs `Z:`,
  FTS5 `plm_search`, `occurrences`, `compare`, `plm_top_assemblies`, §docx (stdlib zipfile/OOXML).
- `Prog\SKILL_prog_3d_viewer_edges.md` — **high**, 3D-плеер/S3D1..S3D4, рёбра и камерный канон. Указатель: единый дом — этот скилл (§2 формула видимости per-frame, §7–§8 smooth-группы по `normalIndex`, §10–§11 разнесёнки S3D4, §12 канон камеры `ET_AZ=90, ET_EL=30, up=[0,0,-1]`, изотропный `szM = sxM = syM`, закон владельца 1:1). Карта здесь — только указатель, тело не пересказывать; main 5067 B / 36 строк, нарезан F-3 проход 5: 4 ref в `Prog\references\` — 3986/5290/7393/26115 B.
- `Prog\SKILL_prog_wp_3d_bridge.md` — high, «Мост на сайт» steklosfera33.ru: PHP-сниппет Code Snippets (nowdoc, приёмник `X-Steklo-Token`), портативный `catalog_3d_sync.py` (stdlib, пульт 8770), ФАКТ 20.12.2026: анонимный `/wp-json/` = 404.
- `Prog\SKILL_prog_steklosfera33_site.md` — high, сайт steklosfera33.ru: архитектура WP 7.2/PHP 8.3/префикс `ms_`/тема maksimsov/AO 3.1.18, карточки products, вёрстка+FOUSC, SEO/мусор, правила безопасных правок; main 5224 B / 39 строк, нарезан F-3 проход 4: 4 ref в `Prog\references\` — 4282/3007/17526/20936 B.
- **Указатели в `Prog\` (1 строка):** `crash\SKILL_editor_too_large.md`, `IDE\SKILL_ide_local_agent_cline.md`. (`Prog\SKILL_prog_agent_protocol.md` — теперь тело протокола агента, перенесено из корня.)
- **Команды запуска и консоли:** `Powershell\SKILL_powershell_index.md` (`SKILL_powershell_ps51_gotchas`, `SKILL_powershell_plm_reader_sync`), `Python\SKILL_python_index.md` (`SKILL_python_plm_reader_commands`).
- `IDE\SKILL_ide_PLAN_AUTO.md` (исполнение утверждённого плана: baseline + CR, паспорт пункта, маршрутизатор ошибок, антипетля, развилки А/Б, ревью кода, релизный чек-лист с evidence; дополнение к SKILL_ide_handover.md.)

---

### 3. Инженерные и Производство
- **Инженерные (`Инженерные\`):**
  - `Инженерные\SKILL_engineering_index.md` (вход направления).
  - `Инженерные\SKILL_engineering_materials_reference.md` (справочник материалов: стали, чугуны, цветные сплавы, пластики).
  - `Инженерные\SKILL_engineering_mechanics.md` (сопромат, динамика, усталость, устойчивость).
  - `Инженерные\SKILL_engineering_heat_hydraulics.md` (теплопередача, гидравлика, пневматика).
  - `Инженерные\SKILL_engineering_casting_hts_master.md` (мастер расчета литья в ХТС).
- **Производство:**
  - `Инженерные\SKILL_engineering_production_mirror.md` (производственный контур по срезам 1С: номенклатура, склад, входящие, запуск, отгрузки, расчет якоря и цикла).

---

### 4. PDF, Web, Интерфейсы и Спецнаправления
- **PDF (`PDF\`):** `PDF\SKILL_pdf_index.md` (вход), `PDF\SKILL_pdf_routine.md` (**critical**, main 4655 B / 39 строк, нарезан F-3 проход 6: 4 ref в `PDF\references\` — 2868/7891/12780/13077 B, вывод и обновление PDF чертежей), `PDF\SKILL_pdf_control.md` (**high**, контроль дублей и пар).
- **Web и Визия (`Web\`):** `Web\SKILL_web_index.md`, `SKILL_web_vision_limits.md` (границы чтения сайтов и изображений).
- **Окна GUI (`Prog\`):** `Prog\SKILL_prog_windows_gui.md` — **critical**, Tkinter-стандарт дома: `ui_common.make_root`/`minsize`, `Thread + root.after`, дизайн-константы, README/СТОП, `SettingsTable`, `result_tree` + `summary` (процент), `RulesEditor`, приёмка `design_check.py`/`win_check`.
- **Очистка сборок (`Ветерок\`):** `Ветерок\SKILL_veterok_index.md` (вход), `SKILL_veterok_postregen.md`, `SKILL_veterok_creoson_gotchas.md`, `SKILL_veterok_program.md`.
- **Архив B&W/ОКНА (урна):** `D:\AI\tmp\log\urn\repo_cleanup_2026-12-09\B&W\` и `...\ОКНА\` — исторические конспекты (плагины SMART*, 52 проверки SMARTUpdate, дизайн окон). Не руководство: взятое в развитие зафиксировано в `D:\AI\ЭСТАФЕТЫ\PLAN_AGENT_EVOLUTION.md`, живой стандарт окон — `Prog\SKILL_prog_windows_gui.md`.
- **Трейлы (`Трейлы\`):** `Трейлы\SKILL_trails_index.md` (журнал сессий Creo `TRAIL_JOURNAL.md`).
- **Локальные модели (узел `LLM\`, плоский):** `LLM\SKILL_llm_ollama_index.md` (**critical**, раннер Ollama), `LLM\SKILL_llm_ollama_answer_measurement.md`, `LLM\SKILL_llm_ollama_answer_vs_thinking.md`, `LLM\SKILL_llm_ollama_num_predict_for_reasoning_models.md`, `LLM\SKILL_llm_ollama_vram_orphan_runners.md`, `LLM\SKILL_llm_ollama_model_size_and_arch_selection.md`; Strata — `LLM\SKILL_llm_strata_index.md`, `LLM\SKILL_llm_strata_revive.md`. (Папки `OLAMA\` и `Strata\` ликвидированы 09.12.2026.)
- **Проектирование промптов (`PROMPT\`):** `PROMPT\SKILL_prompt_index.md` (указатель правил проектирования промптов); также `PROMPT\SKILL_prompt_rules_edit_loop_ai.md` (правила правки промптов/правил ИИ; main 4009 B / 61 строк (.Count), нарезан F-3 проход 9: факты, команды, пути и красные линии — 4 ref в `PROMPT\references\` — 4687/3715/9248/9133 B).
- **DPI-обход (`FENnotKVN\`):** `FENnotKVN\SKILL_fennotkvn_index.md` (архитектура 3 ОС, движки ciadpi/winws, формат strategies.json, маркер NEED_ENGINE_UPDATE); находки — `FENnotKVN\SKILL_fennotkvn_findings.md` (свободные туннели, поведение линии, аудит); T01/туннель — `FENnotKVN\SKILL_fennotkvn_t01.md`; грабли — `FENnotKVN\SKILL_fennotkvn_grabli.md`; продолжение — `FENnotKVN\SKILL_fennotkvn_continuation.md`; живой замер линии — `FENnotKVN\SKILL_fennotkvn_line_probe.md`; матрица транспортов 2026 — `FENnotKVN\SKILL_fennotkvn_transports.md`; Android v2 (ПК-тесты, libbox/line_diag, byedpi) — `FENnotKVN\SKILL_fennotkvn_android_v2.md`.

---

### 5. Общее (Core), Аудит и Автономный Агент
- **Ядро и управление (корень и `CORE\`):**
  - `CORE\SKILL_core_anti_hallucination.md`, `CORE\SKILL_core_edit_gotchas.md`, `CORE\SKILL_core_parallel_legs.md`, `IDE\SKILL_ide_local_agent_cline.md`, `IDE\SKILL_ide_subagent_orchestration.md`, `IDE\SKILL_ide_noga_health.md`, `IDE\SKILL_ide_handover.md` — **critical**.
  - `CORE\SKILL_CHARGE.md` (main 2469 B / 38 строк, нарезан F-3: тела доменов — 3 ref в `CORE\references\`; генерируется `D:\AI\tools\agent\dev\skills_charge.py` — при перезапуске генератора однофайловая карта восстановится) и `CORE\SKILL_CHARGE_START.md` (стартовый набор; main 2108 B / 25 строк, нарезан F-3 проход 2: 4 ref в `CORE\references\` — 35452/10754/12710/26124 B; генерируется тем же `dev\skills_charge.py` (`OUT_START` стр. 22), при перезапуске однофайловый набор восстановится, структуру refs надо переносить заново).
  - `CORE\CULTURE_files.md`, `CORE\company_conventions.md`, `CORE\strategy.md`, `CORE\PASSPORT.md`, `CORE\AGENT_MAP.md`, `CORE\AGENT_WORK_MAP.md`, `CORE\BACKLOG_tools.md`, `CORE\SKILL_core_api.md` (**точка входа темы «API дома»**: API-слой подпрограмм — управление без скриптов через `api\in|out`, каркас свой у каждой программы; ссылка на API Creo — `Creo\API\`; панель Агента: реестр-контракт + serve-слой — внутри `CORE\AGENT_MAP.md`, транспорт `api\in|out` — `CORE\SKILL_core_api.md`; эталон каркаса UP-017 — `D:\AI\tools\agent\frame_reference.json` (группы A–E, CLI-мост, витрина `ui\subprograms.html`, ручки реестра 5+run/apply, честные статусы 401/403; headless-мост `prog_api_start`/`prog_host.py`, матрица `prog_bridge_matrix` — запуск любой программы без окна)).
- **Аудит (`AUDIT\`):**
  - `AUDIT\SKILL_audit_protocol.md` (правила аудита репозитория).
  - `AUDIT\SKILL_audit_program.md` (аудит программ дома: одна база, одни настройки, проверка ручек; main 5756 B / 49 строк, нарезан F-3 проход 2: 4 ref в `AUDIT\references\` — 6754/14644/42222/3180 B).
  - `AUDIT\SKILL_audit_code_review.md` (независимое код-ревью PR/diff, AST-карта зависимостей/вызовов, валидация против ТЗ; гейты `py_compile`/`bridge_check`/`skills_check`/`culture_check`).
  - **Аудит мостов → `AUDIT\SKILL_audit_protocol.md` §7Б / `D:\AI\tools\AUDIT_PROGRAMM\check\bridge_check.py`** (Закон №7 «Четыре Моста»: CLI+API+HTTP+UI+README+smoke; `prog_bridge_matrix`).
- **Крахи и ошибки (`crash\`, `Ошибки\`):**
  - `crash\SKILL_crash_constitution.md` (правило вылетов, шаблоны), `crash\SKILL_crash_index.md` (навигатор по всем крах-скиллам), `crash\SKILL_crash_plan-loop-replan-no-exec.md` (указатель), `crash\SKILL_crash_unwired_command.md` (команда вне реестра — вписан 10.12.2026), `crash\SKILL_crash_intent-words-text-loop.md` (текстовая петля намерений без вызова — `.clinerules` §4.7).
  - `Ошибки\SKILL_errors_index.md` (карта ошибок), `Ошибки\ERR_creoson.md`, `Ошибки\ERR_creoson_write_ops.md`.
- **Внешние шаблоны агентов (`agents\`):**
  - `agents\SKILL_authoring_standard.md`, `agents\rag-architect\SKILL_rag_architect.md`, `agents\skill-security-auditor\SKILL_skill_security_auditor.md`, `agents\zero-hallucination-coder\SKILL_zero_hallucination_coder.md` (main 9951 B / 86 строк (.Count), нарезан F-3 проход 11: 4 ref в `agents\zero-hallucination-coder\references\`).
- **Для автономного Python-агента (не для Cline):**
  - `MANIFEST.md` (закон Python-агента), `AGENT_index.md` (вход агента), `Prog\SKILL_prog_agent_protocol.md` (формат `[TOOL]`/`[ANSWER]`).

---

## ЗОЛОТОЙ СТАНДАРТ НОВОГО СКИЛЛА

Каждый новый скилл `SKILL_<имя>.md` обязан следовать структуре:
1. **Паспорт (Passport):** шапка YAML (`name`, `system`, `description` с `Use when:`, `when`, `priority`, `date`).
2. **Домен (Domain):** к какому направлению относится.
3. **Привычки (Habits/Rules):** конкретные, однозначные правила работы без противоречий с `.clinerules`.
4. **Инструменты (Tools/Methods):** список методов, скриптов и команд, которые использует скилл.
5. **Крах-протокол (Crash-Protocol):** специфические ошибки и как их фиксировать.
6. **Проба (Probe):** как проверить, что скилл или инструмент работает (тесты/проверки).
7. **Указатель (Pointer):** если файл перенесен, по старому пути оставляется указатель в одну строку; дублирование тела запрещено.
8. **Связи (Related):** задать вопрос «знание из какого скилла **меняет решение здесь**?»; раздел связей появляется **только если ответ есть** (по наличию, не по квоте); предусловия и границы — в голове файла после паспорта, родственные — в хвосте. Формат и критерий — `agents\SKILL_authoring_standard.md`, «Паттерн 4» (не дублируется здесь).
9. **Накопление знаний:** при отсутствии нужного скилла, его неточности или появлении новых фактов/методов в работе **ОБЯЗАТЕЛЬНО** включить в итог/эстафету список предложений (создать/обновить `SKILL_*.md` + суть); сама правка — только после прямого разрешения владельца.

## Запланировано / Архив (файла нет)

- `SKILL_creoson_inbox_deepseek.md` — **planned** (CREOSON, долги темы); файла нет.
- `SKILL_bw_plugins.md` — **archive** (B&W Plugins Suite; архив `D:\AI\tmp\log\urn\repo_cleanup_2026-12-09\B&W\`); файла нет.
- `SKILL_lit_economics.md` — **planned** (Creo/LIT, экономика производства); файла нет.
