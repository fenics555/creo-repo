# Рабочая схема и список правок (reference)

> Правила и красные линии остаются в main [SKILL_ide_cline_context_mechanism.md](../SKILL_ide_cline_context_mechanism.md) §8, §9. Сюда перенесено дословно (F-3, проход 11, 27.12.2026).

§8 — дословно:
```
D:\AI\                                   <- РАБОЧАЯ ПАПКА Cline (открыть папку -> правила подхватятся)
├── .clinerules                          <- ПРАВИЛА (ФАЙЛ, 12 411 б; Cline подставляет АВТО)
├── repo\SKILL_index.md                  <- КАРТА скиллов (упомянута в законе, строка 49)
├── repo\**\SKILL_*.md                   <- СКИЛЛЫ дома (196 шт; читаются read_file по триггерам)
└── tools\agent\skills_index\            <- ИНДЕКС ПО СМЫСЛУ (3 руки: CLI/окно/визард)
    └── skills_index.py search "<задача>"   <- когда имя скилла неизвестно
```

§9 — дословно:
- Заменить все ссылки `D:\AI\repo\INDEX\find_skill.ps1` -> `tools\agent\skills_index\skills_index.py`.
- Удалить `D:\AI\repo\INDEX\` целиком (PowerShell-референс; в `repo` не должно быть исполняющих).
- СДЕЛАНО 15.10.2026: ссылки в `checks\README.md`, `README.md`, `D:\AI\tools\agent_settings\skills\SKILL_stand_single_and_seed.md`,
  `PROMPT\SKILL_prompt_rules_edit_loop_ai.md`, `SKILL_ide_cline_context_mechanism.md` -> заменены.
- ОСТАЛОСЬ: `check_3_skills.ps1:90`, `SUITE.md:50,304,312`, `config\paths.ps1:13`,
  `laws\law_04.md:36` (закон — правка ТОЛЬКО с разрешения владельца), `tmp\scripts\_gen_variants.ps1:16`.