# Обработка и промпт (reference)

> Правила и красные линии остаются в main [SKILL_ide_cline_context_mechanism.md](../SKILL_ide_cline_context_mechanism.md) §2, §3. Сюда перенесено дословно (F-3, проход 11, 27.12.2026).

§2 — дословно:
```javascript
// три ТИПА сущностей:
type:"rule"      -> directories:[...], includeFile:(i,a)=> i===".clinerules"||...,
                     parseFile:(i)=> parse(i.content, workspacePath), resolveId:(i)=>id(i.name)
type:"skill"     -> discoverFiles, parseFile -> {name, description, instructions, frontmatter}
type:"workflow"  -> ...
// загрузка: loadDefinition(): обход директорий -> readFile(utf8) -> parseFile -> resolveId -> РЕЕСТР
getRegisteredRules()  -> [...registry.rules]
getRegisteredTools()  -> [...registry.tools]
getRegisteredMcpServers()
// + ПЕРЕКЛЮЧАТЕЛИ: localClineRulesToggles (вкл/выкл отдельного правила),
//   globalClineRulesToggles, remoteRulesToggles
```

§3 — дословно:
```javascript
// в шаблоне промпта есть ПЛЕЙСХОЛДЕР:
.replace("{{CLINE_RULES}}", h)   // h = собранный текст ПРАВИЛ
// ВЫВОД: ПРАВИЛА подставляются в промпт ТЕКСТОМ, АВТОМАТИЧЕСКИ.
```