# Что и где ищет (reference)

> Правила и красные линии остаются в main [SKILL_ide_cline_context_mechanism.md](../SKILL_ide_cline_context_mechanism.md) §1. Сюда перенесено дословно (F-3, проход 11, 27.12.2026).

```javascript
// директории ПРАВИЛ (функция типа yP):
<workspacePath>\.clinerules          // ФАЙЛ правил (наш случай: D:\AI\.clinerules)
<workspacePath>\.cline
+ globalRules (глобальные правила)

// СКИЛЛЫ / WORKFLOWS / HOOKS (функция pEi):
<workspacePath>\.clinerules\skills        // <- СКИЛЛЫ ЗДЕСЬ
<workspacePath>\.clinerules\workflows
<workspacePath>\.clinerules\hooks
<workspacePath>\.cline\...
<workspacePath>\.claude\skills            // поддержка формата Claude
<workspacePath>\.agents\skills

// константы:
oxr=".clinerules"; $ht=".cline";
clineRules=".clinerules"; workflows=".clinerules/workflows"; hooksDir=".clinerules/hooks";
clineruleSkillsDir=".clinerules/skills"; clineSkillsDir=".cline/skills";
claudeSkillsDir=".claude/skills"; agentsSkillsDir=".agents/skills";
wue="AGENTS.md";
```