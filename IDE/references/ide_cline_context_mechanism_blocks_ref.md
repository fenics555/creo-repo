# Шаблоны и блоки промпта (reference)

> Правила и красные линии остаются в main [SKILL_ide_cline_context_mechanism.md](../SKILL_ide_cline_context_mechanism.md) §3А, §4. Сюда перенесено дословно (F-3, проход 11, 27.12.2026).

8 плейсхолдеров (§3А) — дословно:
**8 ПЛЕЙСХОЛДЕРОВ CLINE:** `{{PLATFORM_NAME}}` · `{{CURRENT_DATE}}` · `{{IDE_NAME}}` · `{{CWD}}` ·
`{{CLINE_METADATA}}` · `{{CLINE_RULES}}` · `{{SKILL_NAME}}` · `{{USER_CURRENT_INPUT}}`

Порядок блоков (§3А) — дословно:
**ПОРЯДОК БЛОКОВ (ACT / `rNu`) — что Cline пишет САМ (12 блоков):**
```
[1] РОЛЬ         "You are Cline, an AI coding agent... use the tools available"
[2] КОНТЕКСТ     "Always gather all the necessary context before starting..." + "validate at the end"
[3] ЧЕСТНОСТЬ    "If you need more information, use tools or ask for clarification instead of
                  making assumptions or lies."
[4] ОКРУЖЕНИЕ    "Environment you are running in:\n<env>\n1. Platform ... 4. Working Directory\n</env>"
[5] REMEMBER     code conventions · confirmed libraries · no placeholders · assumptions ·
                  planning process · absolute paths · ПАРАЛЛЕЛИЗМ инструментов · verify at end
[6] ОБРЯД        "Begin by analyzing the user's input and gathering context. Then, present your
                  plan at the start of your response along with tool calls before proceeding."
[7] ПРОАКТИВНОСТЬ "REMEMBER, be helpful and proactive! Don't ask for permission to do something
                  when you can do it! Do not indicate you will be using a tool unless you
                  are actually going to use it."
[8] ИНСТРУМЕНТЫ   "IMPORTANT: Always include tool calls in your response until the task is completed."
[9] ФИНАЛ         "When you have completed the task... provide a summary... Always validate your answer"
[10] ИСКЛЮЧЕНИЕ   "If user asked a simple question without any coding context, answer directly."
[11] {{CLINE_RULES}}      ← ПРАВИЛА В САМОМ КОНЦЕ
[12] {{CLINE_METADATA}}
```

Механизм (§3А) — дословно:
**Механизм (живая цитата кода):**
```javascript
return p.replace("{{PLATFORM_NAME}}",i).replace("{{CWD}}",d).replace("{{CURRENT_DATE}}",...)
  .replace("{{IDE_NAME}}",e).replace("{{CLINE_METADATA}}",...).replace("{{CLINE_RULES}}",h).trim()
```

§4 — дословно:
## 4. КАК МОДЕЛЬ ПОЛУЧАЕТ СКИЛЛЫ — ЧЕРЕЗ ИНСТРУМЕНТ
```javascript
use_skill  ->  tool:"useSkill"  ->  аргумент: skill_name | skill | name
```
(Аналог: `read_file`, но по «имени скилла», а не по пути.)